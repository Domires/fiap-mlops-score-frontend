"""
Configurações para o frontend da aplicação de Credit Score
"""

# Configurações da API
API_CONFIG = {
    "local_endpoint": "http://localhost:8000/predict",
    "production_endpoint": "https://your-api-gateway-url.amazonaws.com/prod/predict",
    "timeout": 30,
    "retry_attempts": 3
}

# Configurações do Streamlit
STREAMLIT_CONFIG = {
    "page_title": "Análise de Score de Crédito",
    "page_icon": "💳",
    "layout": "wide",
    "initial_sidebar_state": "expanded"
}

# Mapeamento de campos para exibição
FIELD_LABELS = {
    "Age": "Idade",
    "Annual_Income": "Renda Anual",
    "Monthly_Inhand_Salary": "Salário Mensal Líquido",
    "Num_Bank_Accounts": "Número de Contas Bancárias",
    "Num_Credit_Card": "Número de Cartões de Crédito",
    "Interest_Rate": "Taxa de Juros Média",
    "Num_of_Loan": "Número de Empréstimos",
    "Outstanding_Debt": "Dívidas Pendentes",
    "Credit_Utilization_Ratio": "Taxa de Utilização do Crédito",
    "Total_EMI_per_month": "Total EMI Mensal",
    "Amount_invested_monthly": "Investimento Mensal",
    "Monthly_Balance": "Saldo Médio Mensal"
}

# Opções para campos categóricos
CATEGORICAL_OPTIONS = {
    "Occupation": [
        "Engineer", "Manager", "Developer", "Analyst", "Teacher", "Doctor", 
        "Lawyer", "Accountant", "Sales", "Marketing", "Student", "Other"
    ],
    "Month": [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December"
    ],
    "Type_of_Loan": [
        "Personal Loan", "Home Loan", "Auto Loan", "Student Loan", 
        "Credit Card Loan", "Payday Loan", "Other"
    ],
    "Credit_Mix": ["Good", "Standard", "Poor", "Excellent"],
    "Credit_History_Age": [
        "0-1 Years", "1-3 Years", "3-5 Years", "5-10 Years", "10+ Years"
    ],
    "Payment_of_Min_Amount": ["Yes", "No"],
    "Payment_Behaviour": [
        "High_spent_Small_value_payments", "Low_spent_Small_value_payments", 
        "High_spent_Medium_value_payments", "Low_spent_Medium_value_payments",
        "High_spent_Large_value_payments", "Low_spent_Large_value_payments"
    ]
}

# Valores padrão para o formulário
DEFAULT_VALUES = {
    "Age": 30,
    "Annual_Income": 50000.0,
    "Monthly_Inhand_Salary": 4000.0,
    "Num_Bank_Accounts": 2,
    "Num_Credit_Card": 2,
    "Interest_Rate": 15.0,
    "Num_of_Loan": 1,
    "Delay_from_due_date": 0,
    "Num_of_Delayed_Payment": 0,
    "Changed_Credit_Limit": 0,
    "Num_Credit_Inquiries": 2,
    "Outstanding_Debt": 5000.0,
    "Credit_Utilization_Ratio": 30.0,
    "Total_EMI_per_month": 500.0,
    "Amount_invested_monthly": 200.0,
    "Monthly_Balance": 2000.0,
    "Month": "March",
    "Occupation": "Engineer",
    "Type_of_Loan": "Personal Loan",
    "Credit_Mix": "Standard",
    "Credit_History_Age": "3-5 Years",
    "Payment_of_Min_Amount": "No",
    "Payment_Behaviour": "Low_spent_Medium_value_payments"
}

# Mensagens de ajuda para cada campo
FIELD_HELP = {
    "Age": "Sua idade em anos",
    "Annual_Income": "Sua renda anual em reais",
    "Monthly_Inhand_Salary": "Valor líquido que você recebe mensalmente",
    "Num_Bank_Accounts": "Quantas contas bancárias você possui",
    "Num_Credit_Card": "Quantos cartões de crédito você possui",
    "Interest_Rate": "Taxa de juros média dos seus produtos",
    "Num_of_Loan": "Quantos empréstimos você possui",
    "Delay_from_due_date": "Média de dias de atraso nos pagamentos",
    "Num_of_Delayed_Payment": "Quantos pagamentos você atrasou nos últimos meses",
    "Changed_Credit_Limit": "Quantas vezes seu limite foi alterado",
    "Num_Credit_Inquiries": "Número de consultas ao seu CPF",
    "Outstanding_Debt": "Total de dívidas em aberto",
    "Credit_Utilization_Ratio": "Percentual do limite de crédito utilizado",
    "Total_EMI_per_month": "Valor total de parcelas mensais (EMI)",
    "Amount_invested_monthly": "Valor médio investido mensalmente",
    "Monthly_Balance": "Saldo médio mantido em conta",
    "Month": "Mês de referência para a análise",
    "Occupation": "Sua profissão atual",
    "Type_of_Loan": "Tipo principal de empréstimo",
    "Credit_Mix": "Diversidade dos seus produtos de crédito",
    "Credit_History_Age": "Há quanto tempo você possui histórico de crédito",
    "Payment_of_Min_Amount": "Você costuma pagar apenas o valor mínimo?",
    "Payment_Behaviour": "Padrão de gastos e pagamentos"
}