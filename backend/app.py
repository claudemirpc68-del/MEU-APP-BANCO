from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime

app = Flask(__name__)
CORS(app)

# ========================================
# DADOS EM MEMORIA
# ========================================
clientes = {}

# ========================================
# CONFIGURACOES
# ========================================
LIMITE_SAQUES_DIARIOS = 3
LIMITE_SAQUE = 500.00

# ========================================
# FUNCOES AUXILIARES
# ========================================

def validar_cpf(cpf):
    cpf = str(cpf).strip().replace(".", "").replace("-", "")
    if len(cpf) != 11 or not cpf.isdigit():
        return None
    return cpf

def validar_valor(valor):
    try:
        valor = float(valor)
        if valor <= 0:
            return None
        return valor
    except (ValueError, TypeError):
        return None

def resetar_saques_diarios(cpf):
    cliente = clientes[cpf]
    hoje = datetime.now().strftime("%Y-%m-%d")
    if cliente["data_ultimo_saque"] != hoje:
        cliente["saques_hoje"] = 0
        cliente["data_ultimo_saque"] = hoje

# ========================================
# ROTAS DA API
# ========================================

@app.route("/", methods=["GET"])
def index():
    return jsonify({
        "nome": "MINI CAIXA ATM API",
        "versao": "1.0.0",
        "endpoints": [
            "POST /clientes - Cadastrar cliente",
            "GET /clientes - Listar clientes",
            "GET /clientes/<cpf> - Buscar cliente",
            "POST /deposito - Realizar deposito",
            "POST /saque - Realizar saque",
            "GET /extrato/<cpf> - Ver extrato"
        ]
    })

@app.route("/clientes", methods=["POST"])
def cadastrar_cliente():
    data = request.get_json()

    if not data:
        return jsonify({"erro": "Dados nao fornecidos"}), 400

    nome = data.get("nome", "").strip()
    cpf_input = data.get("cpf", "")

    # Validar nome
    if not nome or len(nome) < 2:
        return jsonify({"erro": "Nome deve ter pelo menos 2 caracteres"}), 400

    # Validar CPF
    cpf = validar_cpf(cpf_input)
    if cpf is None:
        return jsonify({"erro": "CPF invalido! Use apenas 11 numeros"}), 400

    # Verificar duplicidade
    if cpf in clientes:
        return jsonify({"erro": "Cliente com este CPF ja cadastrado"}), 409

    # Cadastrar
    clientes[cpf] = {
        "nome": nome,
        "cpf": cpf,
        "saldo": 0.0,
        "saques_hoje": 0,
        "data_ultimo_saque": None,
        "extrato": []
    }

    return jsonify({
        "mensagem": "Cliente cadastrado com sucesso",
        "cliente": {
            "nome": nome,
            "cpf": cpf
        }
    }), 201

@app.route("/clientes", methods=["GET"])
def listar_clientes():
    lista = []
    for cpf, cliente in clientes.items():
        lista.append({
            "nome": cliente["nome"],
            "cpf": cpf,
            "saldo": cliente["saldo"]
        })
    return jsonify({"clientes": lista})

@app.route("/clientes/<cpf>", methods=["GET"])
def buscar_cliente(cpf):
    cpf = validar_cpf(cpf)
    if cpf is None:
        return jsonify({"erro": "CPF invalido"}), 400

    if cpf not in clientes:
        return jsonify({"erro": "Cliente nao encontrado"}), 404

    cliente = clientes[cpf]
    return jsonify({
        "nome": cliente["nome"],
        "cpf": cpf,
        "saldo": cliente["saldo"],
        "saques_hoje": cliente["saques_hoje"]
    })

@app.route("/deposito", methods=["POST"])
def depositar():
    data = request.get_json()

    if not data:
        return jsonify({"erro": "Dados nao fornecidos"}), 400

    cpf_input = data.get("cpf", "")
    valor = data.get("valor", 0)

    # Validar CPF
    cpf = validar_cpf(cpf_input)
    if cpf is None:
        return jsonify({"erro": "CPF invalido"}), 400

    if cpf not in clientes:
        return jsonify({"erro": "Cliente nao encontrado"}), 404

    # Validar valor
    valor = validar_valor(valor)
    if valor is None:
        return jsonify({"erro": "Valor invalido! Use apenas numeros positivos"}), 400

    # Realizar deposito
    cliente = clientes[cpf]
    cliente["saldo"] += valor
    cliente["extrato"].append({
        "tipo": "DEPOSITO",
        "valor": valor,
        "data": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
        "saldo_apos": cliente["saldo"]
    })

    return jsonify({
        "mensagem": "Deposito realizado com sucesso",
        "valor": valor,
        "saldo_atual": cliente["saldo"]
    })

@app.route("/saque", methods=["POST"])
def sacar():
    data = request.get_json()

    if not data:
        return jsonify({"erro": "Dados nao fornecidos"}), 400

    cpf_input = data.get("cpf", "")
    valor = data.get("valor", 0)

    # Validar CPF
    cpf = validar_cpf(cpf_input)
    if cpf is None:
        return jsonify({"erro": "CPF invalido"}), 400

    if cpf not in clientes:
        return jsonify({"erro": "Cliente nao encontrado"}), 404

    # Validar valor
    valor = validar_valor(valor)
    if valor is None:
        return jsonify({"erro": "Valor invalido! Use apenas numeros positivos"}), 400

    cliente = clientes[cpf]
    resetar_saques_diarios(cpf)

    # Verificar limite de saques diarios
    if cliente["saques_hoje"] >= LIMITE_SAQUES_DIARIOS:
        return jsonify({"erro": "Limite diario de saques atingido"}), 400

    # Verificar limite por saque
    if valor > LIMITE_SAQUE:
        return jsonify({"erro": f"Valor excede o limite por saque (R$ {LIMITE_SAQUE:.2f})"}), 400

    # Verificar saldo
    if valor > cliente["saldo"]:
        return jsonify({"erro": "Saldo insuficiente"}), 400

    # Realizar saque
    cliente["saldo"] -= valor
    cliente["saques_hoje"] += 1
    cliente["data_ultimo_saque"] = datetime.now().strftime("%Y-%m-%d")
    cliente["extrato"].append({
        "tipo": "SAQUE",
        "valor": valor,
        "data": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
        "saldo_apos": cliente["saldo"]
    })

    return jsonify({
        "mensagem": "Saque realizado com sucesso",
        "valor": valor,
        "saldo_atual": cliente["saldo"],
        "saques_restantes": LIMITE_SAQUES_DIARIOS - cliente["saques_hoje"]
    })

@app.route("/extrato/<cpf>", methods=["GET"])
def ver_extrato(cpf):
    cpf = validar_cpf(cpf)
    if cpf is None:
        return jsonify({"erro": "CPF invalido"}), 400

    if cpf not in clientes:
        return jsonify({"erro": "Cliente nao encontrado"}), 404

    cliente = clientes[cpf]
    return jsonify({
        "cliente": cliente["nome"],
        "cpf": cpf,
        "saldo_atual": cliente["saldo"],
        "movimentacoes": cliente["extrato"]
    })

# ========================================
# INICIAR SERVIDOR
# ========================================

if __name__ == "__main__":
    print("=" * 50)
    print("  MINI CAIXA ATM - Backend Flask API")
    print("  http://localhost:5000")
    print("=" * 50)
    app.run(debug=True, port=5000)
