"""
Testes funcionais para MINI CAIXA ATM
Execute com: python tests/test_cases.py
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'backend'))

from datetime import datetime

# Simula os dados do backend para testes
clientes = {}
LIMITE_SAQUES_DIARIOS = 3
LIMITE_SAQUE = 500.00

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

def cadastrar_cliente(nome, cpf):
    cpf = validar_cpf(cpf)
    if cpf is None:
        return False, "CPF invalido"
    if not nome or len(nome) < 2:
        return False, "Nome invalido"
    if cpf in clientes:
        return False, "Cliente ja cadastrado"
    
    clientes[cpf] = {
        "nome": nome,
        "saldo": 0.0,
        "saques_hoje": 0,
        "data_ultimo_saque": None,
        "extrato": []
    }
    return True, "Sucesso"

def depositar(cpf, valor):
    cpf = validar_cpf(cpf)
    if cpf is None or cpf not in clientes:
        return False, "Cliente nao encontrado"
    
    valor = validar_valor(valor)
    if valor is None:
        return False, "Valor invalido"
    
    clientes[cpf]["saldo"] += valor
    clientes[cpf]["extrato"].append({
        "tipo": "DEPOSITO",
        "valor": valor,
        "data": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
        "saldo_apos": clientes[cpf]["saldo"]
    })
    return True, clientes[cpf]["saldo"]

def sacar(cpf, valor):
    cpf = validar_cpf(cpf)
    if cpf is None or cpf not in clientes:
        return False, "Cliente nao encontrado"
    
    valor = validar_valor(valor)
    if valor is None:
        return False, "Valor invalido"
    
    resetar_saques_diarios(cpf)
    cliente = clientes[cpf]
    
    if cliente["saques_hoje"] >= LIMITE_SAQUES_DIARIOS:
        return False, "Limite diario atingido"
    
    if valor > LIMITE_SAQUE:
        return False, "Valor excede limite por saque"
    
    if valor > cliente["saldo"]:
        return False, "Saldo insuficiente"
    
    cliente["saldo"] -= valor
    cliente["saques_hoje"] += 1
    cliente["data_ultimo_saque"] = datetime.now().strftime("%Y-%m-%d")
    cliente["extrato"].append({
        "tipo": "SAQUE",
        "valor": valor,
        "data": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
        "saldo_apos": cliente["saldo"]
    })
    return True, cliente["saldo"]

def get_extrato(cpf):
    cpf = validar_cpf(cpf)
    if cpf is None or cpf not in clientes:
        return None
    return clientes[cpf]

# ========================================
# CASOS DE TESTE
# ========================================

def test_validar_cpf():
    """Testa validacao de CPF"""
    print("Teste: Validacao de CPF")
    
    # CPF valido
    assert validar_cpf("12345678901") == "12345678901", "Deve aceitar CPF valido"
    
    # CPF com formatacao
    assert validar_cpf("123.456.789-01") == "12345678901", "Deve aceitar CPF formatado"
    
    # CPF invalido - muito curto
    assert validar_cpf("12345") is None, "Deve rejeitar CPF curto"
    
    # CPF invalido - letras
    assert validar_cpf("1234567890a") is None, "Deve rejeitar CPF com letras"
    
    print("  [OK] CPFs validados corretamente")

def test_validar_valor():
    """Testa validacao de valores"""
    print("Teste: Validacao de valores")
    
    # Valor valido
    assert validar_valor(100) == 100, "Deve aceitar valor valido"
    assert validar_valor(50.50) == 50.50, "Deve aceitar valor decimal"
    
    # Valor invalido
    assert validar_valor(-10) is None, "Deve rejeitar valor negativo"
    assert validar_valor(0) is None, "Deve rejeitar zero"
    assert validar_valor("abc") is None, "Deve rejeitar texto"
    
    print("  [OK] Valores validados corretamente")

def test_cadastrar_cliente():
    """Testa cadastro de clientes"""
    print("Teste: Cadastro de cliente")
    
    # Cadastro valido
    ok, msg = cadastrar_cliente("Joao Silva", "12345678901")
    assert ok, f"Falha no cadastro: {msg}"
    assert "12345678901" in clientes, "Cliente deve estar no dicionario"
    
    # Cadastro duplicado
    ok, msg = cadastrar_cliente("Maria", "12345678901")
    assert not ok, "Nao deve permitir CPF duplicado"
    
    # Cadastro com nome muito curto
    ok, msg = cadastrar_cliente("A", "98765432100")
    assert not ok, "Nao deve permitir nome com menos de 2 caracteres"
    
    # Cadastro com CPF invalido
    ok, msg = cadastrar_cliente("Pedro", "123")
    assert not ok, "Nao deve permitir CPF invalido"
    
    print("  [OK] Cadastros validados corretamente")

def test_deposito():
    """Testa operacoes de deposito"""
    print("Teste: Deposito")
    
    # Deposito valido
    ok, saldo = depositar("12345678901", 200)
    assert ok, "Deposito deve ser aceito"
    assert saldo == 200, f"Saldo deve ser 200, recebeu {saldo}"
    
    # Outro deposito
    ok, saldo = depositar("12345678901", 150)
    assert ok, "Segundo deposito deve ser aceito"
    assert saldo == 350, f"Saldo deve ser 350, recebeu {saldo}"
    
    # Deposito em cliente inexistente
    ok, msg = depositar("00000000000", 100)
    assert not ok, "Nao deve depositar em cliente inexistente"
    
    # Deposito com valor negativo
    ok, msg = depositar("12345678901", -50)
    assert not ok, "Nao deve aceitar valor negativo"
    
    # Deposito com zero
    ok, msg = depositar("12345678901", 0)
    assert not ok, "Nao deve aceitar zero"
    
    print("  [OK] Depositos validados corretamente")

def test_saque():
    """Testa operacoes de saque"""
    print("Teste: Saque")
    
    # Saque valido
    ok, saldo = sacar("12345678901", 100)
    assert ok, "Saque deve ser aceito"
    assert saldo == 250, f"Saldo deve ser 250, recebeu {saldo}"
    
    # Saque acima do saldo
    ok, msg = sacar("12345678901", 1000)
    assert not ok, "Nao deve permitir saque acima do saldo"
    
    # Saque acima do limite por operacao
    ok, msg = sacar("12345678901", 600)
    assert not ok, "Nao deve permitir saque acima de R$ 500"
    
    # Saque em cliente inexistente
    ok, msg = sacar("00000000000", 50)
    assert not ok, "Nao deve sacar de cliente inexistente"
    
    print("  [OK] Saques validados corretamente")

def test_limite_saques_diarios():
    """Testa limite diario de saques"""
    print("Teste: Limite diario de saques")
    
    # Cadastrar novo cliente para teste
    cadastrar_cliente("Teste Limite", "11111111111")
    depositar("11111111111", 1000)
    
    # Realizar 3 saques (limite)
    ok, _ = sacar("11111111111", 100)
    assert ok, "Primeiro saque deve ser aceito"
    
    ok, _ = sacar("11111111111", 100)
    assert ok, "Segundo saque deve ser aceito"
    
    ok, _ = sacar("11111111111", 100)
    assert ok, "Terceiro saque deve ser aceito"
    
    # Quarto saque deve ser rejeitado
    ok, msg = sacar("11111111111", 100)
    assert not ok, "Quarto saque deve ser rejeitado por limite diario"
    assert "limite" in msg.lower(), "Mensagem deve mencionar limite"
    
    print("  [OK] Limite diario funcionando corretamente")

def test_extrato():
    """Testa geracao de extrato"""
    print("Teste: Extrato")
    
    # Extrato de cliente existente
    extrato = get_extrato("12345678901")
    assert extrato is not None, "Extrato deve ser encontrado"
    assert len(extrato["extrato"]) > 0, "Extrato deve ter movimentacoes"
    
    # Extrato de cliente inexistente
    extrato = get_extrato("99999999999")
    assert extrato is None, "Extrato de cliente inexistente deve ser None"
    
    # Cliente novo deve ter extrato vazio
    cadastrar_cliente("Novo Cliente", "22222222222")
    extrato = get_extrato("22222222222")
    assert len(extrato["extrato"]) == 0, "Cliente novo deve ter extrato vazio"
    
    print("  [OK] Extratos gerados corretamente")

def test_selecao_cliente_inexistente():
    """Testa selecao de cliente inexistente"""
    print("Teste: Selecao de cliente inexistente")
    
    # Tentar operar com cliente que nao existe
    ok, msg = depositar("99999999999", 100)
    assert not ok, "Nao deve operar com cliente inexistente"
    
    ok, msg = sacar("99999999999", 100)
    assert not ok, "Nao deve operar com cliente inexistente"
    
    extrato = get_extrato("99999999999")
    assert extrato is None, "Extrato de inexistente deve ser None"
    
    print("  [OK] Clientes inexistente tratados corretamente")

# ========================================
# EXECUCAO DOS TESTES
# ========================================

def run_all_tests():
    print("=" * 50)
    print("  MINI CAIXA ATM - Testes Funcionais")
    print("=" * 50)
    print()
    
    tests = [
        test_validar_cpf,
        test_validar_valor,
        test_cadastrar_cliente,
        test_deposito,
        test_saque,
        test_limite_saques_diarios,
        test_extrato,
        test_selecao_cliente_inexistente,
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            test()
            passed += 1
        except AssertionError as e:
            print(f"  [FALHOU] {test.__name__}: {e}")
            failed += 1
        except Exception as e:
            print(f"  [ERRO] {test.__name__}: {e}")
            failed += 1
    
    print()
    print("=" * 50)
    print(f"  Resultado: {passed} passaram, {failed} falharam")
    print("=" * 50)
    
    return failed == 0

if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
