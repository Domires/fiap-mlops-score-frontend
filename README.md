# 💳 Frontend - Sistema de Análise de Score de Crédito

![Frontend - Sistema de Análise de Score de Crédito](frontend-print.png)

## 🎯 Visão Geral

Interface web desenvolvida em **Streamlit** para o sistema de classificação de score de crédito. Permite que usuários insiram suas informações financeiras e recebam análises detalhadas do seu perfil creditício.

---

## ✨ Funcionalidades

### 📋 **Formulário Interativo**
- **Informações Pessoais**: Idade, profissão, mês de análise
- **Dados Financeiros**: Renda, salário, saldo, contas e cartões
- **Informações de Crédito**: Empréstimos, atrasos, consultas
- **Comportamento Financeiro**: Mix de crédito, histórico, padrões de pagamento

### 📊 **Análise Completa**
- **Classificação**: Good 🟢 / Standard 🟡 / Poor 🔴
- **Probabilidades**: Distribuição detalhada por categoria
- **Confiança**: Nível de certeza da predição
- **Dicas Personalizadas**: Sugestões baseadas no resultado

### 🎨 **Interface Moderna**
- Design responsivo e intuitivo
- Sidebar com informações e dicas
- Visualizações em tempo real
- Feedback visual com cores e emojis

---

## 🚀 Como Executar

### **1. Instalação das Dependências**
```bash
cd frontend
pip install streamlit requests
```

### **2. Executar a Aplicação**
```bash
streamlit run app.py
```

**Ou especificando a porta:**
```bash
streamlit run app.py --server.port 8501
```

### **3. Acessar no Navegador**
```
http://localhost:8501
```

---

## 🔌 Integração com API

### **Configuração Automática**
A aplicação tenta se conectar automaticamente com:
1. **API Local**: `http://localhost:8000/predict`
2. **API Produção**: Configurada via secrets

### **Configuração Manual**
Criar arquivo `.streamlit/secrets.toml`:
```toml
[default]
API-ENDPOINT = "https://sua-api.amazonaws.com/prod/predict"
API-KEY = "sua-chave-api"
```

### **Teste de Integração**
```bash
python test_integration.py
```

---

## 📁 Estrutura de Arquivos

```
frontend/
├── app.py                 # Aplicação principal Streamlit
├── config.py             # Configurações e constantes
├── test_integration.py   # Testes de integração
├── requirements.txt      # Dependências Python
├── README.md            # Documentação
├── .streamlit/
│   └── config.toml      # Configuração do Streamlit
└── .devcontainer/       # Configuração para desenvolvimento
```

---

## 🎨 Componentes da Interface

### **1. Cabeçalho**
- Título principal
- Descrição do sistema
- Explicação das categorias

### **2. Sidebar**
- Informações sobre segurança
- Dicas para melhorar o score
- Instruções de uso

### **3. Formulário Principal**
Dividido em seções:
- 👤 **Informações Pessoais**
- 💰 **Informações Financeiras** 
- 🏦 **Informações de Crédito**
- 💳 **Comportamento Financeiro**

### **4. Resultados**
- 🎯 **Classificação Principal**
- 📊 **Distribuição de Probabilidades**
- ℹ️ **Informações da Análise**
- 💡 **Dicas Personalizadas**

### **5. Seção Educativa**
- 📈 **Fatores de Importância**
- 📊 **Gráficos Explicativos**

---

## 🔧 Configurações

### **Personalização de Tema**
Editar `.streamlit/config.toml`:
```toml
[theme]
primaryColor = "#FF6B6B"        # Cor principal
backgroundColor = "#FFFFFF"     # Fundo
secondaryBackgroundColor = "#F0F2F6"  # Fundo secundário
textColor = "#262730"          # Texto
```

### **Configuração do Servidor**
```toml
[server]
port = 8501
address = "localhost"
maxUploadSize = 200
```

---

## 🧪 Testes

### **Teste de Integração**
```bash
python test_integration.py
```

**Verifica:**
- ✅ Conexão com a API
- ✅ Formato dos dados
- ✅ Resposta da classificação
- ✅ Simulação completa

### **Teste Manual**
1. Executar aplicação: `streamlit run app.py`
2. Preencher formulário com dados de teste
3. Clicar em "Realizar Classificação"
4. Verificar resultado

---

## 📊 Exemplo de Uso

### **Dados de Entrada**
```json
{
    "Age": 35,
    "Annual_Income": 65000,
    "Monthly_Inhand_Salary": 5200,
    "Credit_Utilization_Ratio": 28.5,
    "Outstanding_Debt": 8000,
    "Occupation": "Software Engineer"
}
```

### **Resultado Esperado**
```
🟢 Good (80% confiança)

Probabilidades:
🟢 Good: 75%
🟡 Standard: 20%  
🔴 Poor: 5%

💡 Dica: Mantenha esse excelente histórico!
```

---

## 🔒 Segurança e Privacidade

### **Proteções Implementadas**
- ✅ Dados não são armazenados
- ✅ Processamento em tempo real
- ✅ Comunicação segura com API
- ✅ Validação de entrada

### **Boas Práticas**
- Não armazenar informações sensíveis
- Usar HTTPS em produção
- Validar todos os inputs
- Logs seguros

---

## 🚀 Deploy em Produção

### **Streamlit Cloud**
1. Fazer upload do código para GitHub
2. Conectar com Streamlit Cloud
3. Configurar secrets
4. Deploy automático

### **Docker**
```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

### **AWS/Azure/GCP**
- Configurar variáveis de ambiente
- Ajustar endpoint da API
- Configurar balanceamento de carga

---

## 💡 Troubleshooting

### **Erro de Conexão com API**
```bash
❌ Erro de conexão com a API
```
**Solução:** Verificar se API está rodando

### **Erro de Dependências**
```bash
pip install streamlit requests
```

### **Porta em Uso**
```bash
streamlit run app.py --server.port 8502
```

### **Problemas de Cache**
- Limpar cache: `Ctrl + F5`
- Restart aplicação: `Ctrl + C` e executar novamente

---

## 📞 Suporte

### **Logs de Debug**
Ativar logs detalhados em `config.toml`:
```toml
[logger]
level = "debug"
```

### **Teste de Conectividade**
```bash
python test_integration.py
```

### **Verificação da API**
```bash
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"data": {"Age": 30, "Annual_Income": 50000}}'
```

---

## 🎯 Próximos Passos

### **Melhorias Planejadas**
- [ ] Histórico de análises
- [ ] Comparação temporal
- [ ] Gráficos avançados
- [ ] Export de relatórios
- [ ] Autenticação de usuários

### **Integrações Futuras**
- [ ] Base de dados para histórico
- [ ] Notificações por email
- [ ] API de relatórios
- [ ] Dashboard administrativo

---

## 📋 Changelog

### **v1.0.0 - Inicial**
- ✅ Interface completa
- ✅ Integração com API
- ✅ Sistema de classificação
- ✅ Visualizações responsivas
- ✅ Testes de integração

---

**🎉 Frontend totalmente funcional e integrado com a API de Credit Score!**