#!/usr/bin/env python3
"""
Teste de integração entre frontend e API de credit score
"""

import sys
import os
import requests
import json

def test_api_connection():
    """Testa a conexão com a API local"""
    
    print("🧪 TESTE DE INTEGRAÇÃO FRONTEND-API")
    print("=" * 50)
    
    # URL da API (ajustar conforme necessário)
    api_url = "http://localhost:8000/predict"
    
    # Dados de teste
    test_payload = {
        "data": {
            "Age": 35,
            "Annual_Income": 65000,
            "Monthly_Inhand_Salary": 5200,
            "Num_Bank_Accounts": 2,
            "Num_Credit_Card": 2,
            "Interest_Rate": 11.5,
            "Num_of_Loan": 1,
            "Delay_from_due_date": 2,
            "Num_of_Delayed_Payment": 1,
            "Changed_Credit_Limit": 5,
            "Num_Credit_Inquiries": 2,
            "Outstanding_Debt": 8000,
            "Credit_Utilization_Ratio": 28.5,
            "Total_EMI_per_month": 950,
            "Amount_invested_monthly": 800,
            "Monthly_Balance": 3200,
            "Month": "March",
            "Occupation": "Software Engineer",
            "Type_of_Loan": "Personal Loan",
            "Credit_Mix": "Good",
            "Credit_History_Age": "8 Years",
            "Payment_of_Min_Amount": "No",
            "Payment_Behaviour": "Low_spent_Medium_value_payments"
        }
    }
    
    headers = {
        "Content-Type": "application/json"
    }
    
    try:
        print("🔄 Testando conexão com API...")
        print(f"📡 URL: {api_url}")
        
        response = requests.post(
            api_url, 
            headers=headers, 
            data=json.dumps(test_payload),
            timeout=30
        )
        
        print(f"📊 Status Code: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print("✅ API respondeu com sucesso!")
            print(f"🎯 Predição: {result.get('prediction', 'N/A')}")
            print(f"📊 Confiança: {result.get('confidence', 0)*100:.1f}%")
            print(f"📋 Modelo: {result.get('model_name', 'N/A')}")
            print("🎉 INTEGRAÇÃO FUNCIONANDO!")
            return True
        else:
            print(f"❌ Erro na API: {response.status_code}")
            print(f"📄 Resposta: {response.text}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Erro de conexão!")
        print("💡 A API não está rodando. Execute:")
        print("   cd ../api")
        print("   python src/app.py")
        return False
        
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")
        return False

def simulate_streamlit_call():
    """Simula uma chamada do Streamlit"""
    
    print("\n" + "=" * 50)
    print("🎭 SIMULAÇÃO DE CHAMADA DO STREAMLIT")
    print("=" * 50)
    
    # Simular dados do formulário Streamlit
    streamlit_data = {
        "age": 42,
        "annual_income": 120000,
        "monthly_salary": 9500,
        "num_bank_accounts": 3,
        "num_credit_cards": 2,
        "interest_rate": 6.5,
        "num_loans": 1,
        "outstanding_debt": 15000,
        "credit_utilization_ratio": 18.0,
        "total_emi": 2500,
        "amount_invested_monthly": 3000,
        "monthly_balance": 8500,
        "occupation": "Senior Manager",
        "credit_mix": "Excellent"
    }
    
    # Converter para formato da API
    api_payload = {
        "data": {
            "Age": streamlit_data["age"],
            "Annual_Income": streamlit_data["annual_income"],
            "Monthly_Inhand_Salary": streamlit_data["monthly_salary"],
            "Num_Bank_Accounts": streamlit_data["num_bank_accounts"],
            "Num_Credit_Card": streamlit_data["num_credit_cards"],
            "Interest_Rate": streamlit_data["interest_rate"],
            "Num_of_Loan": streamlit_data["num_loans"],
            "Outstanding_Debt": streamlit_data["outstanding_debt"],
            "Credit_Utilization_Ratio": streamlit_data["credit_utilization_ratio"],
            "Total_EMI_per_month": streamlit_data["total_emi"],
            "Amount_invested_monthly": streamlit_data["amount_invested_monthly"],
            "Monthly_Balance": streamlit_data["monthly_balance"],
            # Valores padrão para campos não no formulário simplificado
            "Delay_from_due_date": 0,
            "Num_of_Delayed_Payment": 0,
            "Changed_Credit_Limit": 0,
            "Num_Credit_Inquiries": 1,
            "Month": "March",
            "Occupation": streamlit_data["occupation"],
            "Type_of_Loan": "Personal Loan",
            "Credit_Mix": streamlit_data["credit_mix"],
            "Credit_History_Age": "5-10 Years",
            "Payment_of_Min_Amount": "No",
            "Payment_Behaviour": "Low_spent_Medium_value_payments"
        }
    }
    
    print("📋 Dados simulados do Streamlit:")
    print(f"   👤 Idade: {streamlit_data['age']} anos")
    print(f"   💰 Renda: R$ {streamlit_data['annual_income']:,.2f}")
    print(f"   💳 Utilização de crédito: {streamlit_data['credit_utilization_ratio']:.1f}%")
    print(f"   👔 Profissão: {streamlit_data['occupation']}")
    
    # Tentar chamada
    try:
        api_url = "http://localhost:8000/predict"
        headers = {"Content-Type": "application/json"}
        
        response = requests.post(
            api_url,
            headers=headers,
            data=json.dumps(api_payload),
            timeout=30
        )
        
        if response.status_code == 200:
            result = response.json()
            print("\n✅ Resultado da análise:")
            print(f"🎯 Score: {result.get('prediction', 'N/A')}")
            print(f"📊 Confiança: {result.get('confidence', 0)*100:.1f}%")
            
            probs = result.get('probabilities', {})
            if probs:
                print("📊 Probabilidades:")
                for score, prob in probs.items():
                    emoji = "🟢" if score == "Good" else "🟡" if score == "Standard" else "🔴"
                    print(f"   {emoji} {score}: {prob*100:.1f}%")
            
            return True
        else:
            print(f"❌ Erro: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ Erro na simulação: {e}")
        return False

def main():
    """Função principal do teste"""
    
    print("🚀 INICIANDO TESTES DE INTEGRAÇÃO")
    print()
    
    # Teste 1: Conexão básica
    api_ok = test_api_connection()
    
    # Teste 2: Simulação Streamlit
    if api_ok:
        streamlit_ok = simulate_streamlit_call()
        
        print("\n" + "=" * 50)
        print("📊 RESUMO DOS TESTES")
        print("=" * 50)
        print(f"🔌 API Básica: {'✅ OK' if api_ok else '❌ FALHOU'}")
        print(f"🎭 Streamlit Sim: {'✅ OK' if streamlit_ok else '❌ FALHOU'}")
        
        if api_ok and streamlit_ok:
            print("\n🎉 INTEGRAÇÃO 100% FUNCIONAL!")
            print("✅ Frontend pode se conectar com a API")
            print("🚀 Pronto para executar: streamlit run app.py")
        else:
            print("\n⚠️ Problemas na integração")
            print("💡 Verifique se a API está rodando")
    else:
        print("\n❌ API não está disponível")
        print("💡 Execute primeiro a API na pasta ../api")
    
    print("\n🔧 PRÓXIMOS PASSOS:")
    print("1. Se API estiver OK → streamlit run app.py")
    print("2. Se API não estiver OK → cd ../api && python test_simple.py")
    print("3. Para executar frontend → streamlit run app.py --server.port 8501")

if __name__ == "__main__":
    main()