#!/usr/bin/env python3
"""
Demo do frontend integrado - funciona sem API externa
"""

import streamlit as st
import json
import random
from datetime import datetime

# Configuração da página
st.set_page_config(
    page_title="Análise de Score de Crédito - DEMO",
    page_icon="💳",
    layout="wide",
    initial_sidebar_state="collapsed"
)

def simulate_api_call(payload):
    """Simula uma chamada da API localmente"""
    
    data = payload.get('data', {})
    
    # Extrair informações principais
    age = data.get('Age', 30)
    income = data.get('Annual_Income', 50000)
    credit_util = data.get('Credit_Utilization_Ratio', 30)
    debt = data.get('Outstanding_Debt', 5000)
    
    # Lógica de score
    score = 0
    if income > 80000:
        score += 3
    elif income > 50000:
        score += 2
    elif income > 30000:
        score += 1
    
    if credit_util < 20:
        score += 2
    elif credit_util < 40:
        score += 1
    
    if debt < 5000:
        score += 2
    elif debt < 15000:
        score += 1
    
    if age > 35:
        score += 1
    
    # Classificação
    if score >= 6:
        prediction = "Good"
        confidence = 0.85
        probabilities = {"Poor": 0.05, "Standard": 0.10, "Good": 0.85}
    elif score >= 3:
        prediction = "Standard"
        confidence = 0.70
        probabilities = {"Poor": 0.15, "Standard": 0.70, "Good": 0.15}
    else:
        prediction = "Poor"
        confidence = 0.75
        probabilities = {"Poor": 0.75, "Standard": 0.20, "Good": 0.05}
    
    return {
        "prediction": prediction,
        "confidence": confidence,
        "probabilities": probabilities,
        "model_name": "demo_model_v1.0",
        "model_version": "demo-1.0",
        "timestamp": datetime.now().isoformat()
    }

def show_result(result):
    """Exibe o resultado da análise"""
    
    st.success("✅ Análise de Score de Crédito Concluída!")
    
    prediction = result.get("prediction", "N/A")
    confidence = result.get("confidence", 0)
    probabilities = result.get("probabilities", {})
    
    # Determinar cor e emoji
    if prediction == "Good":
        emoji = "🟢"
        description = "Excelente perfil creditício!"
    elif prediction == "Standard":
        emoji = "🟡"
        description = "Perfil creditício equilibrado"
    else:  # Poor
        emoji = "🔴"
        description = "Perfil creditício requer atenção"
    
    # Resultado principal
    col1, col2, col3 = st.columns(3)
    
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
    
    # Probabilidades
    if probabilities:
        st.subheader("📊 Distribuição de Probabilidades")
        
        prob_cols = st.columns(3)
        
        for i, (score_class, prob) in enumerate(probabilities.items()):
            with prob_cols[i]:
                if score_class == "Good":
                    emoji = "🟢"
                elif score_class == "Standard":
                    emoji = "🟡"
                else:
                    emoji = "🔴"
                
                st.metric(
                    label=f"{emoji} {score_class}",
                    value=f"{prob*100:.1f}%"
                )
                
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

# Interface principal
st.title("💳 Análise de Score de Crédito - DEMO")
st.markdown("---")

# Banner de demo
st.info("🎭 **MODO DEMONSTRAÇÃO** - Esta versão funciona sem API externa para testes do frontend")

# Descrição
st.markdown("""
## Sistema de Classificação de Score de Crédito

Este sistema utiliza **Machine Learning** para classificar o perfil creditício em três categorias:
- 🟢 **Good**: Excelente perfil creditício
- 🟡 **Standard**: Perfil creditício equilibrado  
- 🔴 **Poor**: Perfil creditício que requer atenção

### Preencha as informações abaixo para análise
""")

# Sidebar removida conforme solicitado
# with st.sidebar:
#     st.header("🎭 Modo Demo")
#     st.success("""
#     **Esta é uma demonstração:**
#     - Funciona sem API externa
#     - Usa modelo simulado
#     - Teste todas as funcionalidades
#     - Interface 100% funcional
#     """)
#     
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

# Formulário
st.subheader("Informações Pessoais")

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
        index=2,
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

with col2:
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

# Campos adicionais simplificados para a demo
st.subheader("🏦 Informações Adicionais")

col1, col2 = st.columns(2)

with col1:
    num_loans = st.number_input(
        "Número de Empréstimos", 
        min_value=0, 
        max_value=20, 
        value=1,
        help="Quantos empréstimos você possui"
    )
    
    credit_mix = st.selectbox(
        "Mix de Crédito",
        ["Good", "Standard", "Poor", "Excellent"],
        index=1,
        help="Diversidade dos seus produtos de crédito"
    )

with col2:
    monthly_balance = st.number_input(
        "Saldo Médio Mensal (R$)", 
        min_value=0.0, 
        value=2000.0,
        step=100.0,
        help="Saldo médio mantido em conta"
    )
    
    payment_behaviour = st.selectbox(
        "Comportamento de Pagamento",
        ["Low_spent_Small_value_payments", "High_spent_Small_value_payments", 
         "Low_spent_Medium_value_payments", "High_spent_Medium_value_payments"],
        help="Padrão de gastos e pagamentos"
    )

# Preparar payload
payload = {
    "data": {
        "Age": int(age),
        "Annual_Income": float(annual_income),
        "Monthly_Inhand_Salary": float(monthly_salary),
        "Num_Credit_Card": int(num_credit_cards),
        "Interest_Rate": float(interest_rate),
        "Outstanding_Debt": float(outstanding_debt),
        "Credit_Utilization_Ratio": float(credit_utilization_ratio),
        "Num_of_Loan": int(num_loans),
        "Monthly_Balance": float(monthly_balance),
        "Occupation": occupation,
        "Credit_Mix": credit_mix,
        "Payment_Behaviour": payment_behaviour,
        # Valores padrão para completar o modelo
        "Num_Bank_Accounts": 2,
        "Delay_from_due_date": 0,
        "Num_of_Delayed_Payment": 0,
        "Changed_Credit_Limit": 0,
        "Num_Credit_Inquiries": 1,
        "Total_EMI_per_month": 500.0,
        "Amount_invested_monthly": 200.0,
        "Month": month,
        "Type_of_Loan": "Personal Loan",
        "Credit_History_Age": "3-5 Years",
        "Payment_of_Min_Amount": "No"
    }
}

# Botão de análise
st.markdown("---")

col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    if st.button("Realizar Classificação (DEMO)", type="primary", use_container_width=True):
        with st.spinner("Analisando seu perfil de crédito..."):
            # Simular delay da API
            import time
            time.sleep(1)
            
            # Chamar função simulada
            result = simulate_api_call(payload)
            
            # Exibir resultado
            show_result(result)

# Seção educativa
with st.expander("📊 Entenda os Fatores de Análise"):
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
        col1, col2 = st.columns([3, 1])
        with col1:
            st.progress(importance, text=f"{factor}: {importance*100:.0f}%")
        with col2:
            st.metric("Percentual", f"{importance*100:.0f}%", label_visibility="hidden")

# Rodapé
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666;'>
    🎭 <strong>MODO DEMO:</strong> Esta versão funciona sem API externa para demonstração do frontend.<br>
    💡 <strong>Dica:</strong> Esta análise é baseada em modelo de Machine Learning e deve ser usada apenas como referência.<br>
    🔒 <strong>Privacidade:</strong> Seus dados não são armazenados e são processados de forma segura.
</div>
""", unsafe_allow_html=True)