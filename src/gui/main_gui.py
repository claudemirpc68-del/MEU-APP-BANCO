import tkinter as tk
from tkinter import messagebox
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

def validar_cpf(cpf):
    cpf = cpf.strip().replace(".", "").replace("-", "")
    if len(cpf) != 11 or not cpf.isdigit():
        return None
    return cpf

def validar_valor(valor_str):
    try:
        valor = float(valor_str.replace(",", "."))
        if valor <= 0:
            return None
        return valor
    except (ValueError, AttributeError):
        return None

def formatar_dinheiro(valor):
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

def resetar_saques_diarios(cpf):
    cliente = clientes[cpf]
    hoje = datetime.now().strftime("%Y-%m-%d")
    if cliente["data_ultimo_saque"] != hoje:
        cliente["saques_hoje"] = 0
        cliente["data_ultimo_saque"] = hoje

# ========================================
# VARIAVEIS GLOBAIS GUI
# ========================================
cliente_atual = None
tela_atual = "menu"

# ========================================
# FUNCOES DA GUI
# ========================================

def atualizar_visor(msg):
    visor_var.set(msg)

def limpar_visor():
    visor_var.set("")

def mostrar_tela_menu():
    global tela_atual, cliente_atual
    tela_atual = "menu"
    cliente_atual = None
    atualizar_visor("Bem-vindo ao Caixa Eletronico!\n\n[1] Depositar  [2] Sacar\n[3] Extrato     [4] Cadastrar")

def mostrar_tela_selecaoCliente():
    global tela_atual
    if not clientes:
        messagebox.showinfo("Aviso", "Nenhum cliente cadastrado!\nCadastre um cliente primeiro.")
        return
    tela_atual = "selecao_cliente"
    atualizar_visor("SELECIONAR CLIENTE\n\nDigite o CPF do cliente:")

def mostrar_tela_cadastro():
    global tela_atual
    tela_atual = "cadastro_nome"
    limpar_visor()
    atualizar_visor("CADASTRO DE CLIENTE\n\nDigite o nome do cliente:")

# ========================================
# TECLADO VIRTUAL
# ========================================

def botao_pressionado(valor):
    global tela_atual, cliente_atual

    texto_atual = visor_var.get()

    if tela_atual == "menu":
        if valor == "1":
            mostrar_tela_selecaoCliente()
            if tela_atual == "selecao_cliente":
                limpar_visor()
                atualizar_visor("DEPOSITO\n\nDigite o CPF do cliente:")
        elif valor == "2":
            if not clientes:
                messagebox.showinfo("Aviso", "Nenhum cliente cadastrado!")
                return
            tela_atual = "saque_cpf"
            limpar_visor()
            atualizar_visor("SAQUE\n\nDigite o CPF do cliente:")
        elif valor == "3":
            if not clientes:
                messagebox.showinfo("Aviso", "Nenhum cliente cadastrado!")
                return
            tela_atual = "extrato_cpf"
            limpar_visor()
            atualizar_visor("EXTRATO\n\nDigite o CPF do cliente:")
        elif valor == "4":
            mostrar_tela_cadastro()

    elif tela_atual == "cadastro_nome":
        visor_var.set(texto_atual + valor)

    elif tela_atual == "cadastro_cpf":
        visor_var.set(texto_atual + valor)

    elif tela_atual == "selecao_cliente":
        visor_var.set(texto_atual + valor)

    elif tela_atual == "saque_cpf":
        visor_var.set(texto_atual + valor)

    elif tela_atual == "saque_valor":
        visor_var.set(texto_atual + valor)

    elif tela_atual == "extrato_cpf":
        visor_var.set(texto_atual + valor)

    elif tela_atual == "deposito_valor":
        visor_var.set(texto_atual + valor)

    elif tela_atual == "deposito_cpf":
        visor_var.set(texto_atual + valor)

def cancelar():
    mostrar_tela_menu()
    messagebox.showinfo("Cancelado", "Operacao cancelada!")

def corrigir():
    texto_atual = visor_var.get()
    if len(texto_atual) > 0:
        visor_var.set(texto_atual[:-1])

def voltar():
    mostrar_tela_menu()

def confirmar():
    global tela_atual, cliente_atual

    texto = visor_var.get()
    linhas = texto.split("\n")

    # Extrair ultima linha (digitada pelo usuario)
    entrada = ""
    for linha in reversed(linhas):
        if linha.strip() and not linha.startswith("=") and not linha.startswith("===="):
            entrada = linha.strip()
            break

    if not entrada:
        messagebox.showwarning("Aviso", "Digite algum valor!")
        return

    # --- CADASTRO ---
    if tela_atual == "cadastro_nome":
        if len(entrada) < 2:
            messagebox.showerror("Erro", "Nome deve ter pelo menos 2 caracteres!")
            return
        cliente_atual = {"nome": entrada}
        tela_atual = "cadastro_cpf"
        limpar_visor()
        atualizar_visor(f"Cadastro: {entrada}\n\nDigite o CPF (11 numeros):")

    elif tela_atual == "cadastro_cpf":
        cpf = validar_cpf(entrada)
        if cpf is None:
            messagebox.showerror("Erro", "CPF invalido!\nUse apenas 11 numeros.")
            return
        if cpf in clientes:
            messagebox.showerror("Erro", "Cliente com este CPF ja cadastrado!")
            mostrar_tela_menu()
            return

        clientes[cpf] = {
            "nome": cliente_atual["nome"],
            "saldo": 0.0,
            "saques_hoje": 0,
            "data_ultimo_saque": None,
            "extrato": []
        }
        messagebox.showinfo("Sucesso", f"Cliente cadastrado!\n\nNome: {cliente_atual['nome']}\nCPF: {cpf}")
        mostrar_tela_menu()

    # --- DEPOSITO ---
    elif tela_atual == "selecao_cliente":
        cpf = validar_cpf(entrada)
        if cpf is None or cpf not in clientes:
            messagebox.showerror("Erro", "Cliente nao encontrado!")
            mostrar_tela_menu()
            return
        cliente_atual = cpf
        tela_atual = "deposito_valor"
        limpar_visor()
        cliente = clientes[cpf]
        atualizar_visor(f"DEPOSITO - {cliente['nome']}\nSaldo: {formatar_dinheiro(cliente['saldo'])}\n\nDigite o valor:")

    elif tela_atual == "deposito_valor":
        valor = validar_valor(entrada)
        if valor is None:
            messagebox.showerror("Erro", "Valor invalido!\nUse apenas numeros positivos.")
            return

        cliente = clientes[cliente_atual]
        cliente["saldo"] += valor
        cliente["extrato"].append({
            "tipo": "DEPOSITO",
            "valor": valor,
            "data": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
            "saldo_apos": cliente["saldo"]
        })
        messagebox.showinfo("Sucesso", f"Deposito realizado!\n\nValor: {formatar_dinheiro(valor)}\nNovo saldo: {formatar_dinheiro(cliente['saldo'])}")
        mostrar_tela_menu()

    # --- SAQUE ---
    elif tela_atual == "saque_cpf":
        cpf = validar_cpf(entrada)
        if cpf is None or cpf not in clientes:
            messagebox.showerror("Erro", "Cliente nao encontrado!")
            mostrar_tela_menu()
            return
        cliente_atual = cpf
        resetar_saques_diarios(cpf)
        cliente = clientes[cpf]

        if cliente["saques_hoje"] >= LIMITE_SAQUES_DIARIOS:
            messagebox.showerror("Erro", "Limite diario de saques atingido!\nTente amanha.")
            mostrar_tela_menu()
            return

        tela_atual = "saque_valor"
        limpar_visor()
        atualizar_visor(f"SAQUE - {cliente['nome']}\nSaldo: {formatar_dinheiro(cliente['saldo'])}\nSaques hoje: {cliente['saques_hoje']}/{LIMITE_SAQUES_DIARIOS}\n\nDigite o valor:")

    elif tela_atual == "saque_valor":
        valor = validar_valor(entrada)
        if valor is None:
            messagebox.showerror("Erro", "Valor invalido!")
            return

        cliente = clientes[cliente_atual]

        if valor > LIMITE_SAQUE:
            messagebox.showerror("Erro", f"Valor excede limite!\nMax: {formatar_dinheiro(LIMITE_SAQUE)}")
            return

        if valor > cliente["saldo"]:
            messagebox.showerror("Erro", f"Saldo insuficiente!\nDisponivel: {formatar_dinheiro(cliente['saldo'])}")
            return

        if not messagebox.askyesno("Confirmar Saque", f"Valor: {formatar_dinheiro(valor)}\nNovo saldo: {formatar_dinheiro(cliente['saldo'] - valor)}\n\nConfirma?"):
            mostrar_tela_menu()
            return

        cliente["saldo"] -= valor
        cliente["saques_hoje"] += 1
        cliente["data_ultimo_saque"] = datetime.now().strftime("%Y-%m-%d")
        cliente["extrato"].append({
            "tipo": "SAQUE",
            "valor": valor,
            "data": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
            "saldo_apos": cliente["saldo"]
        })
        messagebox.showinfo("Sucesso", f"Saque realizado!\n\nValor: {formatar_dinheiro(valor)}\nNovo saldo: {formatar_dinheiro(cliente['saldo'])}")
        mostrar_tela_menu()

    # --- EXTRATO ---
    elif tela_atual == "extrato_cpf":
        cpf = validar_cpf(entrada)
        if cpf is None or cpf not in clientes:
            messagebox.showerror("Erro", "Cliente nao encontrado!")
            mostrar_tela_menu()
            return

        cliente = clientes[cpf]
        extrato_texto = f"EXTRATO - {cliente['nome']}\nCPF: {cpf}\n"
        extrato_texto += "=" * 35 + "\n"

        if not cliente["extrato"]:
            extrato_texto += "\nNenhuma movimentacao."
        else:
            for mov in cliente["extrato"]:
                sinal = "-" if mov["tipo"] == "SAQUE" else "+"
                extrato_texto += f"\n{mov['data']}\n"
                extrato_texto += f"  {mov['tipo']}: {sinal}{formatar_dinheiro(mov['valor'])}\n"
                extrato_texto += f"  Saldo: {formatar_dinheiro(mov['saldo_apos'])}"

        extrato_texto += "\n" + "=" * 35
        extrato_texto += f"\nSALDO ATUAL: {formatar_dinheiro(cliente['saldo'])}"

        messagebox.showinfo("Extrato", extrato_texto)
        mostrar_tela_menu()

# ========================================
# JANELA PRINCIPAL
# ========================================

root = tk.Tk()
root.title("Caixa Eletronico - ATM Visual")
root.configure(bg="#1a1a2e")
root.resizable(False, False)

# Visor
visor_var = tk.StringVar()
visor_label = tk.Label(
    root,
    textvariable=visor_var,
    font=("Consolas", 14),
    bg="#0f0f23",
    fg="#00ff88",
    width=35,
    height=6,
    relief="sunken",
    justify="left",
    anchor="nw",
    padx=10,
    pady=10
)
visor_label.grid(row=0, column=0, columnspan=4, pady=10, padx=10)
visor_var.set("Bem-vindo ao Caixa Eletronico!\n\n[1] Depositar  [2] Sacar\n[3] Extrato     [4] Cadastrar")

# Frame para botoes numericos
frame_numeros = tk.Frame(root, bg="#1a1a2e")
frame_numeros.grid(row=1, column=0, columnspan=3, padx=5, pady=5)

botoes_numeros = [
    ('1', 0, 0), ('2', 0, 1), ('3', 0, 2),
    ('4', 1, 0), ('5', 1, 1), ('6', 1, 2),
    ('7', 2, 0), ('8', 2, 1), ('9', 2, 2),
    ('0', 3, 1),
]

for (txt, lin, col) in botoes_numeros:
    btn = tk.Button(
        frame_numeros,
        text=txt,
        font=("Arial", 18, "bold"),
        width=4,
        height=2,
        bg="#16213e",
        fg="white",
        activebackground="#0f3460",
        command=lambda t=txt: botao_pressionado(t)
    )
    btn.grid(row=lin, column=col, padx=3, pady=3)

# Frame para botoes de funcao
frame_funcoes = tk.Frame(root, bg="#1a1a2e")
frame_funcoes.grid(row=1, column=3, padx=10, pady=5)

btn_cancelar = tk.Button(
    frame_funcoes,
    text="CANCEL",
    font=("Arial", 12, "bold"),
    width=10,
    height=2,
    bg="#e94560",
    fg="white",
    activebackground="#ff6b6b",
    command=cancelar
)
btn_cancelar.grid(row=0, column=0, pady=3)

btn_corrigir = tk.Button(
    frame_funcoes,
    text="CORRIGE",
    font=("Arial", 12, "bold"),
    width=10,
    height=2,
    bg="#f9ca24",
    fg="black",
    activebackground="#ffeaa7",
    command=corrigir
)
btn_corrigir.grid(row=1, column=0, pady=3)

btn_ok = tk.Button(
    frame_funcoes,
    text="OK",
    font=("Arial", 12, "bold"),
    width=10,
    height=2,
    bg="#00b894",
    fg="white",
    activebackground="#55efc4",
    command=confirmar
)
btn_ok.grid(row=2, column=0, pady=3)

btn_voltar = tk.Button(
    frame_funcoes,
    text="<< VOLTAR",
    font=("Arial", 10, "bold"),
    width=10,
    height=2,
    bg="#e17055",
    fg="white",
    activebackground="#fab1a0",
    command=voltar
)
btn_voltar.grid(row=3, column=0, pady=3)

# Iniciar
root.mainloop()
