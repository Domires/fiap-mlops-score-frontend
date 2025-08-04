#!/usr/bin/env python3
"""
API local simulada para desenvolvimento do frontend
"""

import sys
import os
import json
from flask import Flask, request, jsonify
import logging

# Adicionar path da API real se disponível
sys.path.append('../api/src')

app = Flask(__name__)

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def create_mock_response(input_data):
    """Cria uma resposta mock baseada nos dados de entrada"""
    
    # Extrair informações principais
    age = input_data.get('Age', 30)
    income = input_data.get('Annual_Income', 50000)
    credit_util = input_data.get('Credit_Utilization_Ratio', 30)
    debt = input_data.get('Outstanding_Debt', 5000)
    
    # Lógica simples para classificação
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
    
    # Determinar classificação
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
        "model_name": "local_mock_model",
        "model_version": "dev-1.0",
        "timestamp": "2025-08-03T23:30:00",
        "input_features": len(input_data),
        "score_details": {
            "income_score": min(3, max(0, (income - 20000) // 30000)),
            "credit_util_score": max(0, 2 - (credit_util // 20)),
            "debt_score": max(0, 2 - (debt // 7500)),
            "age_bonus": 1 if age > 35 else 0,
            "total_score": score
        }
    }

@app.route('/predict', methods=['POST', 'OPTIONS'])
def predict():
    """Endpoint principal para predição"""
    
    # Handle CORS preflight
    if request.method == 'OPTIONS':
        response = jsonify({})
        response.headers.add('Access-Control-Allow-Origin', '*')
        response.headers.add('Access-Control-Allow-Headers', 'Content-Type,Authorization')
        response.headers.add('Access-Control-Allow-Methods', 'POST,OPTIONS')
        return response
    
    try:
        # Log da requisição
        logger.info("🔍 Requisição recebida na API local")
        
        # Verificar content type
        if not request.is_json:
            return jsonify({
                "error": "Content-Type deve ser application/json",
                "status": "error"
            }), 400
        
        # Obter dados
        data = request.get_json()
        
        if not data or 'data' not in data:
            return jsonify({
                "error": "Campo 'data' obrigatório",
                "status": "error"
            }), 400
        
        input_data = data['data']
        logger.info(f"📊 Dados recebidos: {len(input_data)} campos")
        
        # Criar resposta mock
        response = create_mock_response(input_data)
        
        logger.info(f"🎯 Predição: {response['prediction']} ({response['confidence']*100:.1f}% confiança)")
        
        # Adicionar headers CORS
        flask_response = jsonify(response)
        flask_response.headers.add('Access-Control-Allow-Origin', '*')
        flask_response.headers.add('Access-Control-Allow-Headers', 'Content-Type,Authorization')
        flask_response.headers.add('Access-Control-Allow-Methods', 'POST,OPTIONS')
        
        return flask_response
        
    except Exception as e:
        logger.error(f"❌ Erro no processamento: {e}")
        
        error_response = jsonify({
            "error": f"Erro interno: {str(e)}",
            "status": "error"
        })
        error_response.headers.add('Access-Control-Allow-Origin', '*')
        
        return error_response, 500

@app.route('/health', methods=['GET'])
def health():
    """Endpoint de saúde"""
    return jsonify({
        "status": "ok",
        "service": "Credit Score API (Local Mock)",
        "version": "dev-1.0",
        "endpoints": ["/predict", "/health"]
    })

@app.route('/', methods=['GET'])
def home():
    """Página inicial"""
    return jsonify({
        "message": "API Local de Credit Score - Desenvolvimento",
        "status": "running",
        "endpoints": {
            "predict": "/predict (POST)",
            "health": "/health (GET)"
        },
        "usage": {
            "example": {
                "url": "/predict",
                "method": "POST",
                "data": {
                    "data": {
                        "Age": 30,
                        "Annual_Income": 50000,
                        "Credit_Utilization_Ratio": 30
                    }
                }
            }
        }
    })

def main():
    """Função principal"""
    
    print("🚀 INICIANDO API LOCAL PARA DESENVOLVIMENTO")
    print("=" * 60)
    print("📡 Servidor: http://localhost:8000")
    print("🔌 Endpoints:")
    print("   - POST /predict  → Classificação de score")
    print("   - GET  /health   → Status da API")
    print("   - GET  /         → Informações")
    print()
    print("💡 Para testar:")
    print("   curl -X POST http://localhost:8000/predict \\")
    print("     -H 'Content-Type: application/json' \\")
    print("     -d '{\"data\": {\"Age\": 30, \"Annual_Income\": 50000}}'")
    print()
    print("🎯 Para usar com Streamlit:")
    print("   streamlit run app.py")
    print("=" * 60)
    
    # Executar servidor
    try:
        app.run(
            host='localhost',
            port=8000,
            debug=True,
            use_reloader=False  # Evitar restart duplo
        )
    except KeyboardInterrupt:
        print("\n👋 API local finalizada")
    except Exception as e:
        print(f"\n❌ Erro ao executar API: {e}")

if __name__ == "__main__":
    main()