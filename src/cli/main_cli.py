import os
from datetime import datetime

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

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def visor(msg):
    print(f"\n==== VISOR ====================\n{msg}\n===============================")

def mostrar_teclado():
    print("  ==================================")
    print(" |  1   |  2   |  3   | [CANCEL]   |")
    print(" |  4   |  5   |  6   | [CORRIGE]  |")
    print(" |  7   |  8   |  9   |   [OK]     |")
    print(" |      0      | [<< VOLTAR]       |")
    print("  ==================================")

def validar_cpf(cpf):
    """Valida CPF: apenas 11 digitos numericos."""
    cpf = cpf.strip().replace(".", "").replace("-", "")
    if len(cpf) != 11 or not cpf.isdigit():
        return None
    return cpf

def validar_valor(valor_str):
    """Valida e converte valor monetario."""
    try:
        valor = float(valor_str.replace(",", "."))
        if valor <= 0:
            return None
        return valor
    except (ValueError, AttributeError):
        return None

def formatar_dinheiro(valor):
    """Formata valor como moeda brasileira."""
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

def mostrar_tecla_cancelar():
    print("\nPressione [C] para cancelar a operacao.")

def ler_entrada(prompt):
    """Le entrada do usuario com opcao de cancelar."""
    entrada = input(prompt).strip()
    if entrada.lower() == 'c':
        return None
    return entrada

# ========================================
# FUNCOES DE CLIENTE
# ========================================

def cadastrar_cliente():
    clear()
    visor("CADASTRO DE CLIENTE")
    mostrar_teclado()
    mostrar_tecla_cancelar()

    nome = ler_entrada("\nDigite o nome do cliente: ")
    if nome is None:
        visor("Operacao cancelada.")
        input("Pressione Enter para voltar.")
        return

    if not nome or len(nome.strip()) < 2:
        visor("ERRO: Nome deve ter pelo menos 2 caracteres.")
        input("Pressione Enter para voltar.")
        return

    cpf_input = ler_entrada("\nDigite o CPF (11 numeros): ")
    if cpf_input is None:
        visor("Operacao cancelada.")
        input("Pressione Enter para voltar.")
        return

    cpf = validar_cpf(cpf_input)
    if cpf is None:
        visor("ERRO: CPF invalido! Use apenas 11 numeros.")
        input("Pressione Enter para voltar.")
        return

    if cpf in clientes:
        visor("ERRO: Cliente com este CPF ja cadastrado!")
        input("Pressione Enter para voltar.")
        return

    clientes[cpf] = {
        "nome": nome.strip(),
        "saldo": 0.0,
        "saques_hoje": 0,
        "data_ultimo_saque": None,
        "extrato": []
    }

    visor(f"Cliente cadastrado com sucesso!\n\nNome: {nome}\nCPF: {cpf}")
    input("Pressione Enter para voltar.")

def selecionar_cliente():
    """Seleciona um cliente pelo CPF e retorna a chave."""
    clear()
    visor("SELECIONAR CLIENTE")
    mostrar_teclado()
    mostrar_tecla_cancelar()

    if not clientes:
        visor("Nenhum cliente cadastrado.\nCadastre um cliente primeiro.")
        input("Pressione Enter para voltar.")
        return None

    cpf_input = ler_entrada("\nDigite o CPF do cliente: ")
    if cpf_input is None:
        return None

    cpf = validar_cpf(cpf_input)
    if cpf is None or cpf not in clientes:
        visor("ERRO: Cliente nao encontrado!")
        input("Pressione Enter para voltar.")
        return None

    return cpf

def resetar_saques_diarios(cpf):
    """Reseta contador de saques se mudou o dia."""
    cliente = clientes[cpf]
    hoje = datetime.now().strftime("%Y-%m-%d")
    if cliente["data_ultimo_saque"] != hoje:
        cliente["saques_hoje"] = 0
        cliente["data_ultimo_saque"] = hoje

# ========================================
# OPERACOES BANCARIAS
# ========================================

def depositar():
    cpf = selecionar_cliente()
    if cpf is None:
        return

    clear()
    cliente = clientes[cpf]
    visor(f"DEPOSITO\nCliente: {cliente['nome']}\nSaldo atual: {formatar_dinheiro(cliente['saldo'])}")
    mostrar_teclado()
    mostrar_tecla_cancelar()

    valor_input = ler_entrada("\nDigite o valor do deposito: ")
    if valor_input is None:
        visor("Operacao cancelada.")
        input("Pressione Enter para voltar.")
        return

    valor = validar_valor(valor_input)
    if valor is None:
        visor("ERRO: Valor invalido! Use apenas numeros positivos.")
        input("Pressione Enter para voltar.")
        return

    cliente["saldo"] += valor
    cliente["extrato"].append({
        "tipo": "DEPOSITO",
        "valor": valor,
        "data": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
        "saldo_apos": cliente["saldo"]
    })

    visor(f"Deposito realizado com sucesso!\n\nValor: {formatar_dinheiro(valor)}\nNovo saldo: {formatar_dinheiro(cliente['saldo'])}")
    input("Pressione Enter para voltar.")

def sacar():
    cpf = selecionar_cliente()
    if cpf is None:
        return

    cliente = clientes[cpf]
    resetar_saques_diarios(cpf)

    clear()
    visor(f"SAQUE\nCliente: {cliente['nome']}\nSaldo: {formatar_dinheiro(cliente['saldo'])}\nSaques hoje: {cliente['saques_hoje']}/{LIMITE_SAQUES_DIARIOS}")
    mostrar_teclado()
    mostrar_tecla_cancelar()

    # Verifica limite de saques
    if cliente["saques_hoje"] >= LIMITE_SAQUES_DIARIOS:
        visor("ERRO: Limite diario de saques atingido!\nTente novamente amanha.")
        input("Pressione Enter para voltar.")
        return

    valor_input = ler_entrada("\nDigite o valor do saque: ")
    if valor_input is None:
        visor("Operacao cancelada.")
        input("Pressione Enter para voltar.")
        return

    valor = validar_valor(valor_input)
    if valor is None:
        visor("ERRO: Valor invalido! Use apenas numeros positivos.")
        input("Pressione Enter para voltar.")
        return

    # Verifica limite por saque
    if valor > LIMITE_SAQUE:
        visor(f"ERRO: Valor excede o limite por saque!\nLimite: {formatar_dinheiro(LIMITE_SAQUE)}")
        input("Pressione Enter para voltar.")
        return

    # Verifica saldo
    if valor > cliente["saldo"]:
        visor("ERRO: Saldo insuficiente!\n" +
              f"Saldo disponivel: {formatar_dinheiro(cliente['saldo'])}")
        input("Pressione Enter para voltar.")
        return

    # Confirma saque
    clear()
    visor(f"CONFIRMACAO DE SAQUE\n\nValor: {formatar_dinheiro(valor)}\nSaldo atual: {formatar_dinheiro(cliente['saldo'])}\nNovo saldo sera: {formatar_dinheiro(cliente['saldo'] - valor)}")
    print("\n[1] Confirmar  [2] Cancelar")
    mostrar_teclado()

    conf = input("\nEscolha: ").strip()
    if conf != "1":
        visor("Saque cancelado pelo usuario.")
        input("Pressione Enter para voltar.")
        return

    # Realiza saque
    cliente["saldo"] -= valor
    cliente["saques_hoje"] += 1
    cliente["data_ultimo_saque"] = datetime.now().strftime("%Y-%m-%d")
    cliente["extrato"].append({
        "tipo": "SAQUE",
        "valor": valor,
        "data": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
        "saldo_apos": cliente["saldo"]
    })

    visor(f"Saque realizado com sucesso!\n\nValor: {formatar_dinheiro(valor)}\nNovo saldo: {formatar_dinheiro(cliente['saldo'])}")
    input("Pressione Enter para voltar.")

def ver_extrato():
    cpf = selecionar_cliente()
    if cpf is None:
        return

    cliente = clientes[cpf]

    clear()
    visor(f"EXTRATO\nCliente: {cliente['nome']}\nCPF: {cpf}")

    if not cliente["extrato"]:
        print("\nNenhuma movimentacao registrada.")
    else:
        print("\n" + "-" * 50)
        print(f"{'Data':<20} {'Tipo':<12} {'Valor':>12}")
        print("-" * 50)
        for mov in cliente["extrato"]:
            sinal = "-" if mov["tipo"] == "SAQUE" else "+"
            print(f"{mov['data']:<20} {mov['tipo']:<12} {sinal}{formatar_dinheiro(mov['valor']):>12}")
        print("-" * 50)
        print(f"{'SALDO ATUAL':<32} {formatar_dinheiro(cliente['saldo']):>12}")
        print("-" * 50)

    print("\nPressione Enter para voltar ao menu.")
    input()

# ========================================
# MENU PRINCIPAL
# ========================================

def menu():
    visor("Bem-vindo(a) ao Caixa Eletronico!")
    print("\n[1] Depositar  [2] Sacar  [3] Extrato  [4] Cadastrar cliente  [0] Sair")
    mostrar_teclado()

def start():
    while True:
        clear()
        menu()
        opc = input("\nEscolha: ").strip()
        if opc == "1":
            depositar()
        elif opc == "2":
            sacar()
        elif opc == "3":
            ver_extrato()
        elif opc == "4":
            cadastrar_cliente()
        elif opc == "0":
            print("\nSaindo do sistema. Ate logo!\n")
            break
        else:
            visor("Opcao invalida!")
            input("Pressione Enter para tentar novamente.")

if __name__ == '__main__':
    start()
