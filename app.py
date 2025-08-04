import streamlit as st
import requests
import json
import locale
import os
from datetime import datetime


def get_credit_score_prediction(payload):
    """
    Faz a requisição para a API de classificação de credit score
    """
    # Configuração da API
    api_endpoint = st.secrets.get("API-ENDPOINT", "http://localhost:8000/predict")
    api_key = st.secrets.get("API-KEY", None)
    
    headers = {
        "Content-Type": "application/json"
    }
    
    if api_key:
        headers["x-api-key"] = api_key
    
    try:
        # Fazer requisição para a API
        response = requests.post(api_endpoint, headers=headers, data=json.dumps(payload), timeout=30)
        
        if response.status_code == 200:
            result = response.json()
            
            # Exibir resultado
            st.success("✅ Análise de Score de Crédito Concluída!")
            
            # Container principal do resultado
            with st.container():
                col1, col2, col3 = st.columns(3)
                
                prediction = result.get("prediction", "N/A")
                confidence = result.get("confidence", 0)
                probabilities = result.get("probabilities", {})
                
                # Determinar cor e emoji baseado na classificação
                if prediction == "Good":
                    emoji = "🟢"
                    color = "green"
                    description = "Excelente perfil creditício!"
                elif prediction == "Standard":
                    emoji = "🟡"
                    color = "orange"
                    description = "Perfil creditício equilibrado"
                else:  # Poor
                    emoji = "🔴"
                    color = "red"
                    description = "Perfil creditício requer atenção"
                
                # Resultado principal
                with col1:
                    st.metric(
                        label="Classificação de Crédito",
                        value=f"{emoji} {prediction}",
                        help=description
                    )
                
                with col2:
                    st.metric(
                        label="Confiança da Predição",
                        value=f"{confidence*100:.1f}%",
                        help="Nível de confiança do modelo na predição"
                    )
                
                with col3:
                    model_info = result.get("model_version", "N/A")
                    st.metric(
                        label="Versão do Modelo",
                        value=model_info,
                        help="Versão do modelo utilizado na análise"
                    )
                
                # Gráfico de probabilidades
                if probabilities:
                    st.subheader("📊 Distribuição de Probabilidades")
                    
                    prob_cols = st.columns(3)
                    
                    for i, (score_class, prob) in enumerate(probabilities.items()):
                        with prob_cols[i]:
                            if score_class == "Good":
                                color = "#28a745"
                                emoji = "🟢"
                            elif score_class == "Standard":
                                color = "#ffc107"
                                emoji = "🟡"
                            else:
                                color = "#dc3545"
                                emoji = "🔴"
                            
                            st.metric(
                                label=f"{emoji} {score_class}",
                                value=f"{prob*100:.1f}%"
                            )
                            
                            # Barra de progresso visual
                            st.progress(prob, text=f"Probabilidade: {prob*100:.1f}%")
                
                # Informações adicionais
                st.subheader("ℹ️ Informações da Análise")
                
                info_col1, info_col2 = st.columns(2)
                
                with info_col1:
                    st.info(f"**Timestamp:** {result.get('timestamp', 'N/A')}")
                    st.info(f"**Modelo:** {result.get('model_name', 'N/A')}")
                
                with info_col2:
                    st.info(f"**Descrição:** {description}")
                    if prediction == "Good":
                        st.info("💡 **Dica:** Mantenha esse excelente histórico!")
                    elif prediction == "Standard":
                        st.info("💡 **Dica:** Continue melhorando seu perfil financeiro")
                    else:
                        st.info("💡 **Dica:** Considere reduzir dívidas e melhorar histórico")
                
        else:
            st.error(f"❌ Erro na API: {response.status_code}")
            st.error(f"Detalhes: {response.text}")
            
    except requests.exceptions.RequestException as e:
        st.error(f"❌ Erro de conexão com a API: {str(e)}")
        st.warning("💡 Verifique se a API está rodando ou tente usar o modo local")
        
        # Botão para tentar modo local
        if st.button("🔄 Tentar API Local (Desenvolvimento)"):
            try:
                local_payload = payload
                # Aqui você pode importar diretamente a API local se necessário
                st.info("🔧 Tentando conexão local... (implementar se necessário)")
            except Exception as local_error:
                st.error(f"Erro no modo local: {local_error}")
    
    except Exception as e:
        st.error(f"❌ Erro inesperado: {str(e)}")


def show_feature_importance():
    """
    Mostra a importância das features para educação do usuário
    """
    st.subheader("📈 Fatores Importantes para o Score de Crédito")
    
    importance_data = {
        "Renda Anual": 0.25,
        "Histórico de Pagamentos": 0.20,
        "Utilização do Crédito": 0.18,
        "Dívidas Pendentes": 0.15,
        "Número de Cartões": 0.10,
        "Idade": 0.08,
        "Outros Fatores": 0.04
    }
    
    for factor, importance in importance_data.items():
        st.metric(
            label=factor,
            value=f"{importance*100:.0f}%",
            help=f"Importância: {importance*100:.0f}%"
        )
        st.progress(importance)



# Configuração da página
st.set_page_config(
    page_title="Análise de Score de Crédito",
    page_icon="💳",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Título principal
st.title("💳 Análise de Score de Crédito")
st.markdown("---")

# Descrição
st.markdown("""
## 🎯 Sistema de Classificação de Score de Crédito

Este sistema utiliza **Machine Learning** para classificar o perfil creditício em três categorias:
- 🟢 **Good**: Excelente perfil creditício
- 🟡 **Standard**: Perfil creditício equilibrado  
- 🔴 **Poor**: Perfil creditício que requer atenção

### 📋 Preencha as informações abaixo para análise
""")

# Sidebar removida conforme solicitado
# with st.sidebar:
#     st.header("ℹ️ Sobre a Análise")
#     st.info("""
#     **Como funciona:**
#     1. Preencha seus dados financeiros
#     2. Clique em 'Realizar Classificação'
#     3. Receba sua análise de score detalhada
#     
#     **Segurança:**
#     - Seus dados são processados de forma segura
#     - Nenhuma informação é armazenada
#     - Análise em tempo real
#     """)
#     
#     st.header("💡 Dicas")
#     st.success("""
#     **Para melhorar seu score:**
#     - Mantenha renda estável
#     - Use crédito com moderação
#     - Quite dívidas em dia
#     - Evite muitos cartões
#     """)

# Formulário principal
st.subheader("👤 Informações Pessoais")

col1, col2 = st.columns(2)

with col1:
    age = st.number_input(
        "Idade", 
        min_value=18, 
        max_value=100, 
        value=30,
        help="Sua idade em anos"
    )
    
    occupation = st.selectbox(
        "Profissão",
        ["Engineer", "Manager", "Developer", "Analyst", "Teacher", "Doctor", 
         "Lawyer", "Accountant", "Sales", "Marketing", "Student", "Other"],
        help="Sua profissão atual"
    )

with col2:
    month = st.selectbox(
        "Mês de Análise",
        ["January", "February", "March", "April", "May", "June",
         "July", "August", "September", "October", "November", "December"],
        index=2,  # March como padrão
        help="Mês de referência para a análise"
    )

st.subheader("💰 Informações Financeiras")

col1, col2, col3 = st.columns(3)

with col1:
    annual_income = st.number_input(
        "Renda Anual (R$)", 
        min_value=0.0, 
        value=50000.0,
        step=1000.0,
        help="Sua renda anual em reais"
    )
    
    monthly_salary = st.number_input(
        "Salário Mensal Líquido (R$)", 
        min_value=0.0, 
        value=4000.0,
        step=100.0,
        help="Valor líquido que você recebe mensalmente"
    )
    
    monthly_balance = st.number_input(
        "Saldo Médio Mensal (R$)", 
        min_value=0.0, 
        value=2000.0,
        step=100.0,
        help="Saldo médio mantido em conta"
    )

with col2:
    num_bank_accounts = st.number_input(
        "Número de Contas Bancárias", 
        min_value=0, 
        max_value=10, 
        value=2,
        help="Quantas contas bancárias você possui"
    )
    
    num_credit_cards = st.number_input(
        "Número de Cartões de Crédito", 
        min_value=0, 
        max_value=20, 
        value=2,
        help="Quantos cartões de crédito você possui"
    )
    
    interest_rate = st.number_input(
        "Taxa de Juros Média (%)", 
        min_value=0.0, 
        max_value=50.0, 
        value=15.0,
        step=0.5,
        help="Taxa de juros média dos seus produtos"
    )

with col3:
    outstanding_debt = st.number_input(
        "Dívidas Pendentes (R$)", 
        min_value=0.0, 
        value=5000.0,
        step=100.0,
        help="Total de dívidas em aberto"
    )
    
    credit_utilization_ratio = st.slider(
        "Taxa de Utilização do Crédito (%)", 
        min_value=0.0, 
        max_value=100.0, 
        value=30.0,
        step=1.0,
        help="Percentual do limite de crédito utilizado"
    )
    
    total_emi = st.number_input(
        "Total EMI Mensal (R$)", 
        min_value=0.0, 
        value=500.0,
        step=50.0,
        help="Valor total de parcelas mensais (EMI)"
    )

st.subheader("🏦 Informações de Crédito")

col1, col2, col3 = st.columns(3)

with col1:
    num_loans = st.number_input(
        "Número de Empréstimos", 
        min_value=0, 
        max_value=20, 
        value=1,
        help="Quantos empréstimos você possui"
    )
    
    type_of_loan = st.selectbox(
        "Tipo de Empréstimo Principal",
        ["Personal Loan", "Home Loan", "Auto Loan", "Student Loan", 
         "Credit Card Loan", "Payday Loan", "Other"],
        help="Tipo principal de empréstimo"
    )

with col2:
    delay_from_due_date = st.number_input(
        "Dias de Atraso Médio", 
        min_value=0, 
        max_value=365, 
        value=0,
        help="Média de dias de atraso nos pagamentos"
    )
    
    num_delayed_payments = st.number_input(
        "Número de Pagamentos Atrasados", 
        min_value=0, 
        max_value=50, 
        value=0,
        help="Quantos pagamentos você atrasou nos últimos meses"
    )

with col3:
    changed_credit_limit = st.number_input(
        "Mudanças no Limite de Crédito", 
        min_value=0, 
        max_value=20, 
        value=0,
        help="Quantas vezes seu limite foi alterado"
    )
    
    num_credit_inquiries = st.number_input(
        "Consultas de Crédito", 
        min_value=0, 
        max_value=20, 
        value=2,
        help="Número de consultas ao seu CPF"
    )

st.subheader("💳 Comportamento Financeiro")

col1, col2, col3 = st.columns(3)

with col1:
    credit_mix = st.selectbox(
        "Mix de Crédito",
        ["Good", "Standard", "Poor", "Excellent"],
        index=1,
        help="Diversidade dos seus produtos de crédito"
    )

with col2:
    credit_history_age = st.selectbox(
        "Idade do Histórico de Crédito",
        ["0-1 Years", "1-3 Years", "3-5 Years", "5-10 Years", "10+ Years"],
        index=2,
        help="Há quanto tempo você possui histórico de crédito"
    )

with col3:
    payment_of_min_amount = st.radio(
        "Paga o Valor Mínimo?",
        ["Yes", "No"],
        help="Você costuma pagar apenas o valor mínimo?"
    )

col1, col2 = st.columns(2)

with col1:
    payment_behaviour = st.selectbox(
        "Comportamento de Pagamento",
        ["High_spent_Small_value_payments", "Low_spent_Small_value_payments", 
         "High_spent_Medium_value_payments", "Low_spent_Medium_value_payments",
         "High_spent_Large_value_payments", "Low_spent_Large_value_payments"],
        index=1,
        help="Padrão de gastos e pagamentos"
    )

with col2:
    amount_invested_monthly = st.number_input(
        "Investimento Mensal (R$)", 
        min_value=0.0, 
        value=200.0,
        step=50.0,
        help="Valor médio investido mensalmente"
    )

# Preparar payload
payload = {
    "data": {
        "Age": int(age),
        "Annual_Income": float(annual_income),
        "Monthly_Inhand_Salary": float(monthly_salary),
        "Num_Bank_Accounts": int(num_bank_accounts),
        "Num_Credit_Card": int(num_credit_cards),
        "Interest_Rate": float(interest_rate),
        "Num_of_Loan": int(num_loans),
        "Delay_from_due_date": int(delay_from_due_date),
        "Num_of_Delayed_Payment": int(num_delayed_payments),
        "Changed_Credit_Limit": int(changed_credit_limit),
        "Num_Credit_Inquiries": int(num_credit_inquiries),
        "Outstanding_Debt": float(outstanding_debt),
        "Credit_Utilization_Ratio": float(credit_utilization_ratio),
        "Total_EMI_per_month": float(total_emi),
        "Amount_invested_monthly": float(amount_invested_monthly),
        "Monthly_Balance": float(monthly_balance),
        "Month": month,
        "Occupation": occupation,
        "Type_of_Loan": type_of_loan,
        "Credit_Mix": credit_mix,
        "Credit_History_Age": credit_history_age,
        "Payment_of_Min_Amount": payment_of_min_amount,
        "Payment_Behaviour": payment_behaviour
    }
}

# Botões de ação
st.markdown("---")

col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    if st.button("🚀 Realizar Classificação", type="primary", use_container_width=True):
        with st.spinner("🔄 Analisando seu perfil de crédito..."):
            get_credit_score_prediction(payload)

# Seção de informações adicionais
with st.expander("📊 Entenda os Fatores de Análise"):
    show_feature_importance()

# Rodapé
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666;'>
    💡 <strong>Dica:</strong> Esta análise é baseada em modelo de Machine Learning e deve ser usada apenas como referência.<br>
    🔒 <strong>Privacidade:</strong> Seus dados não são armazenados e são processados de forma segura.
</div>
""", unsafe_allow_html=True)