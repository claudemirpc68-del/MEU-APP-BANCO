import tkinter as tk
from tkinter import ttk, messagebox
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
# PALETA DE CORES (Tema ATM Profissional)
# ========================================
CORES = {
    'fundo': '#0a0a1a',
    'painel': '#141428',
    'borda': '#2a2a5a',
    'verde': '#00d474',
    'verde_escuro': '#00a85c',
    'vermelho': '#ff4757',
    'vermelho_escuro': '#cc3a47',
    'amarelo': '#ffc048',
    'amarelo_escuro': '#d9a030',
    'laranja': '#ff7f50',
    'azul': '#4a90d9',
    'branco': '#ffffff',
    'cinza': '#888888',
    'cinza_escuro': '#555555',
    'texto_branco': '#ffffff',
    'texto_verde': '#00d474',
}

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
# CLASSE PRINCIPAL DO APP
# ========================================
class MiniCaixaApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("MINI CAIXA - Caixa Eletronico")
        self.root.geometry("500x750")
        self.root.configure(bg=CORES['fundo'])
        self.root.resizable(False, False)
        
        # Estado da aplicacao
        self.tela_atual = "menu"
        self.cliente_atual = None
        self.entrada_atual = ""
        
        # Construir interface
        self.construir_interface()
        
        # Teclado fisico
        self.root.bind('<Key>', self.tecla_pressionada)
        
    def construir_interface(self):
        # Container principal
        self.main_frame = tk.Frame(self.root, bg=CORES['fundo'])
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Header
        self.criar_header()
        
        # Visor
        self.criar_visor()
        
        # Teclado
        self.criar_teclado()
        
        # Rodape
        self.criar_rodape()
        
    def criar_header(self):
        header_frame = tk.Frame(self.main_frame, bg=CORES['fundo'])
        header_frame.pack(fill=tk.X, pady=(0, 15))
        
        # Logo/Titulo
        logo_frame = tk.Frame(header_frame, bg=CORES['verde'], padx=15, pady=8)
        logo_frame.pack()
        
        tk.Label(
            logo_frame,
            text="MINI CAIXA",
            font=("Helvetica", 18, "bold"),
            bg=CORES['verde'],
            fg=CORES['fundo']
        ).pack()
        
        tk.Label(
            header_frame,
            text="Sistema Bancario Digital",
            font=("Helvetica", 10),
            bg=CORES['fundo'],
            fg=CORES['cinza']
        ).pack(pady=(5, 0))
        
    def criar_visor(self):
        # Frame do visor com borda
        visor_container = tk.Frame(
            self.main_frame,
            bg=CORES['borda'],
            padx=3,
            pady=3
        )
        visor_container.pack(fill=tk.X, pady=(0, 20))
        
        # Visor interno
        visor_frame = tk.Frame(
            visor_container,
            bg=CORES['painel'],
            padx=15,
            pady=15
        )
        visor_frame.pack(fill=tk.BOTH, expand=True)
        
        # Scrollbar para o visor
        self.visor_text = tk.Text(
            visor_frame,
            font=("Consolas", 12),
            bg=CORES['painel'],
            fg=CORES['texto_verde'],
            wrap=tk.WORD,
            relief=tk.FLAT,
            height=10,
            state=tk.DISABLED,
            insertbackground=CORES['verde']
        )
        self.visor_text.pack(fill=tk.BOTH, expand=True)
        
        # Barra de status
        self.status_var = tk.StringVar(value="Sistema pronto")
        status_bar = tk.Label(
            visor_frame,
            textvariable=self.status_var,
            font=("Helvetica", 9),
            bg=CORES['borda'],
            fg=CORES['cinza'],
            pady=3
        )
        status_bar.pack(fill=tk.X, pady=(10, 0))
        
        # Menu inicial
        self.mostrar_menu()
        
    def criar_teclado(self):
        # Frame do teclado
        teclado_frame = tk.Frame(self.main_frame, bg=CORES['fundo'])
        teclado_frame.pack(fill=tk.X, pady=(0, 15))
        
        # Grid de botoes
        # Coluna esquerda: numeros
        numeros_frame = tk.Frame(teclado_frame, bg=CORES['fundo'])
        numeros_frame.pack(side=tk.LEFT, expand=True)
        
        # Layout dos numeros
        numeros = [
            ['1', '2', '3'],
            ['4', '5', '6'],
            ['7', '8', '9'],
            ['', '0', '']
        ]
        
        for i, row in enumerate(numeros):
            for j, num in enumerate(row):
                if num:
                    btn = self.criar_botao_numero(numeros_frame, num, i, j)
                else:
                    # Espaco vazio
                    tk.Frame(numeros_frame, width=70, height=55, bg=CORES['fundo']).grid(
                        row=i, column=j, padx=3, pady=3
                    )
                    
        # Coluna direita: funcoes
        funcoes_frame = tk.Frame(teclado_frame, bg=CORES['fundo'])
        funcoes_frame.pack(side=tk.RIGHT, padx=(10, 0))
        
        # Botoes de funcao
        self.criar_botao_funcao(funcoes_frame, "CANCEL", CORES['vermelho'], CORES['vermelho_escuro'], self.cancelar, 0)
        self.criar_botao_funcao(funcoes_frame, "CORRIGE", CORES['amarelo'], CORES['amarelo_escuro'], self.corrigir, 1)
        self.criar_botao_funcao(funcoes_frame, "OK", CORES['verde'], CORES['verde_escuro'], self.confirmar, 2)
        self.criar_botao_funcao(funcoes_frame, "VOLTAR", CORES['laranja'], '#e06838', self.voltar, 3)
        
    def criar_botao_numero(self, parent, texto, row, col):
        btn = tk.Button(
            parent,
            text=texto,
            font=("Helvetica", 20, "bold"),
            width=3,
            height=2,
            bg=CORES['painel'],
            fg=CORES['branco'],
            activebackground=CORES['borda'],
            activeforeground=CORES['branco'],
            relief=tk.FLAT,
            cursor="hand2",
            command=lambda t=texto: self.digitar(t)
        )
        btn.grid(row=row, column=col, padx=3, pady=3)
        
        # Efeitos hover
        btn.bind("<Enter>", lambda e, b=btn: b.configure(bg=CORES['borda']))
        btn.bind("<Leave>", lambda e, b=btn: b.configure(bg=CORES['painel']))
        
        return btn
        
    def criar_botao_funcao(self, parent, texto, cor, cor_hover, comando, row):
        btn = tk.Button(
            parent,
            text=texto,
            font=("Helvetica", 11, "bold"),
            width=10,
            height=2,
            bg=cor,
            fg=CORES['branco'],
            activebackground=cor_hover,
            activeforeground=CORES['branco'],
            relief=tk.FLAT,
            cursor="hand2",
            command=comando
        )
        btn.grid(row=row, column=0, pady=4, padx=5)
        
        # Efeito hover
        btn.bind("<Enter>", lambda e, b=btn, c=cor_hover: b.configure(bg=c))
        btn.bind("<Leave>", lambda e, b=btn, c=cor: b.configure(bg=c))
        
        return btn
        
    def criar_rodape(self):
        rodape_frame = tk.Frame(self.main_frame, bg=CORES['fundo'])
        rodape_frame.pack(fill=tk.X)
        
        tk.Label(
            rodape_frame,
            text="MINI CAIXA ATM v1.0",
            font=("Helvetica", 8),
            bg=CORES['fundo'],
            fg=CORES['cinza_escuro']
        ).pack()
        
    # ========================================
    # FUNCOES DO VISOR
    # ========================================
    
    def atualizar_visor(self, texto):
        self.visor_text.configure(state=tk.NORMAL)
        self.visor_text.delete(1.0, tk.END)
        self.visor_text.insert(1.0, texto)
        self.visor_text.configure(state=tk.DISABLED)
        
    def atualizar_status(self, texto):
        self.status_var.set(texto)
        
    # ========================================
    # NAVEGACAO E TECLADO
    # ========================================
    
    def tecla_pressionada(self, event):
        if event.char.isdigit():
            self.digitar(event.char)
        elif event.keysym == 'Return':
            self.confirmar()
        elif event.keysym == 'BackSpace':
            self.corrigir()
        elif event.keysym == 'Escape':
            self.cancelar()
            
    def digitar(self, valor):
        self.entrada_atual += valor
        self.atualizar_entrada()
        
    def corrigir(self):
        self.entrada_atual = self.entrada_atual[:-1]
        self.atualizar_entrada()
        
    def cancelar(self):
        self.mostrar_menu()
        self.atualizar_status("Operacao cancelada")
        
    def voltar(self):
        self.mostrar_menu()
        
    def confirmar(self):
        handlers = {
            'menu': self.processar_menu,
            'cadastro_nome': self.cadastrar_nome,
            'cadastro_cpf': self.cadastrar_cpf,
            'deposito_cpf': self.deposito_selecionar_cliente,
            'deposito_valor': self.deposito_valor,
            'saque_cpf': self.saque_selecionar_cliente,
            'saque_valor': self.saque_valor,
            'extrato_cpf': self.extrato_cliente
        }
        
        handler = handlers.get(self.tela_atual)
        if handler:
            handler()
            
    # ========================================
    # TELAS
    # ========================================
    
    def mostrar_menu(self):
        self.tela_atual = "menu"
        self.cliente_atual = None
        self.entrada_atual = ""
        
        texto = """
================================
   BEM-VINDO AO MINI CAIXA
================================

[1] DEPOSITAR
[2] SACAR
[3] EXTRATO
[4] CADASTRAR CLIENTE

Digite uma opcao e pressione OK
ou use os botoes do menu.
        """.strip()
        
        self.atualizar_visor(texto)
        self.atualizar_status("Sistema pronto")
        
    def atualizar_entrada(self):
        titulos = {
            'menu': '',
            'cadastro_nome': 'CADASTRO - NOME DO CLIENTE',
            'cadastro_cpf': 'CADASTRO - DIGITE O CPF',
            'deposito_cpf': 'DEPOSITO - DIGITE O CPF',
            'deposito_valor': f'DEPOSITO - VALOR\nCliente: {self.cliente_atual["nome"] if self.cliente_atual else ""}',
            'saque_cpf': 'SAQUE - DIGITE O CPF',
            'saque_valor': f'SAQUE - VALOR\nCliente: {self.cliente_atual["nome"] if self.cliente_atual else ""}',
            'extrato_cpf': 'EXTRATO - DIGITE O CPF'
        }
        
        titulo = titulos.get(self.tela_atual, '')
        
        texto = f"""
================================
   {titulo}
================================

{self.entrada_atual}
        """.strip()
        
        self.atualizar_visor(texto)
        
    # ========================================
    # PROCESSAMENTO DE ACOES
    # ========================================
    
    def processar_menu(self):
        opcao = self.entrada_atual
        self.entrada_atual = ""
        
        if opcao == "1":
            self.tela_atual = "deposito_cpf"
            self.atualizar_entrada()
        elif opcao == "2":
            self.tela_atual = "saque_cpf"
            self.atualizar_entrada()
        elif opcao == "3":
            self.tela_atual = "extrato_cpf"
            self.atualizar_entrada()
        elif opcao == "4":
            self.tela_atual = "cadastro_nome"
            self.atualizar_entrada()
        else:
            messagebox.showwarning("Atencao", "Opcao invalida!")
            
    def cadastrar_nome(self):
        nome = self.entrada_atual.strip()
        
        if len(nome) < 2:
            messagebox.showerror("Erro", "Nome deve ter pelo menos 2 caracteres!")
            return
            
        self.cliente_atual = {"nome": nome}
        self.tela_atual = "cadastro_cpf"
        self.entrada_atual = ""
        
        texto = f"""
================================
   CADASTRO - DIGITE O CPF
================================

Cliente: {nome}
CPF (11 numeros):
        """.strip()
        
        self.atualizar_visor(texto)
        
    def cadastrar_cpf(self):
        cpf = validar_cpf(self.entrada_atual)
        
        if cpf is None:
            messagebox.showerror("Erro", "CPF invalido!\nUse apenas 11 numeros.")
            self.entrada_atual = ""
            return
            
        if cpf in clientes:
            messagebox.showerror("Erro", "Cliente com este CPF ja cadastrado!")
            self.mostrar_menu()
            return
            
        # Cadastrar cliente
        clientes[cpf] = {
            "nome": self.cliente_atual["nome"],
            "saldo": 0.0,
            "saques_hoje": 0,
            "data_ultimo_saque": None,
            "extrato": []
        }
        
        messagebox.showinfo("Sucesso", 
            f"Cliente cadastrado com sucesso!\n\n"
            f"Nome: {self.cliente_atual['nome']}\n"
            f"CPF: {cpf}"
        )
        
        self.mostrar_menu()
        
    def deposito_selecionar_cliente(self):
        cpf = validar_cpf(self.entrada_atual)
        
        if cpf is None or cpf not in clientes:
            messagebox.showerror("Erro", "Cliente nao encontrado!")
            self.mostrar_menu()
            return
            
        self.cliente_atual = {"cpf": cpf, **clientes[cpf]}
        self.tela_atual = "deposito_valor"
        self.entrada_atual = ""
        
        texto = f"""
================================
   DEPOSITO - VALOR
================================

Cliente: {clientes[cpf]['nome']}
Saldo atual: {formatar_dinheiro(clientes[cpf]['saldo'])}

Digite o valor do deposito:
        """.strip()
        
        self.atualizar_visor(texto)
        
    def deposito_valor(self):
        valor = validar_valor(self.entrada_atual)
        
        if valor is None:
            messagebox.showerror("Erro", "Valor invalido!\nUse apenas numeros positivos.")
            self.entrada_atual = ""
            return
            
        cpf = self.cliente_atual["cpf"]
        clientes[cpf]["saldo"] += valor
        clientes[cpf]["extrato"].append({
            "tipo": "DEPOSITO",
            "valor": valor,
            "data": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
            "saldo_apos": clientes[cpf]["saldo"]
        })
        
        messagebox.showinfo("Sucesso",
            f"Deposito realizado!\n\n"
            f"Valor: {formatar_dinheiro(valor)}\n"
            f"Novo saldo: {formatar_dinheiro(clientes[cpf]['saldo'])}"
        )
        
        self.mostrar_menu()
        
    def saque_selecionar_cliente(self):
        cpf = validar_cpf(self.entrada_atual)
        
        if cpf is None or cpf not in clientes:
            messagebox.showerror("Erro", "Cliente nao encontrado!")
            self.mostrar_menu()
            return
            
        resetar_saques_diarios(cpf)
        
        if clientes[cpf]["saques_hoje"] >= LIMITE_SAQUES_DIARIOS:
            messagebox.showerror("Erro", "Limite diario de saques atingido!\nTente amanha.")
            self.mostrar_menu()
            return
            
        self.cliente_atual = {"cpf": cpf, **clientes[cpf]}
        self.tela_atual = "saque_valor"
        self.entrada_atual = ""
        
        texto = f"""
================================
   SAQUE - VALOR
================================

Cliente: {clientes[cpf]['nome']}
Saldo: {formatar_dinheiro(clientes[cpf]['saldo'])}
Saques hoje: {clientes[cpf]['saques_hoje']}/{LIMITE_SAQUES_DIARIOS}
Limite por saque: {formatar_dinheiro(LIMITE_SAQUE)}

Digite o valor do saque:
        """.strip()
        
        self.atualizar_visor(texto)
        
    def saque_valor(self):
        valor = validar_valor(self.entrada_atual)
        
        if valor is None:
            messagebox.showerror("Erro", "Valor invalido!")
            self.entrada_atual = ""
            return
            
        cpf = self.cliente_atual["cpf"]
        
        if valor > LIMITE_SAQUE:
            messagebox.showerror("Erro", f"Valor excede o limite!\nMaximo: {formatar_dinheiro(LIMITE_SAQUE)}")
            self.entrada_atual = ""
            return
            
        if valor > clientes[cpf]["saldo"]:
            messagebox.showerror("Erro", 
                f"Saldo insuficiente!\n"
                f"Disponivel: {formatar_dinheiro(clientes[cpf]['saldo'])}"
            )
            self.entrada_atual = ""
            return
            
        # Confirma saque
        if not messagebox.askyesno("Confirmar Saque",
            f"Valor: {formatar_dinheiro(valor)}\n"
            f"Novo saldo: {formatar_dinheiro(clientes[cpf]['saldo'] - valor)}\n\n"
            f"Confirma o saque?"
        ):
            self.mostrar_menu()
            return
            
        # Realizar saque
        clientes[cpf]["saldo"] -= valor
        clientes[cpf]["saques_hoje"] += 1
        clientes[cpf]["data_ultimo_saque"] = datetime.now().strftime("%Y-%m-%d")
        clientes[cpf]["extrato"].append({
            "tipo": "SAQUE",
            "valor": valor,
            "data": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
            "saldo_apos": clientes[cpf]["saldo"]
        })
        
        messagebox.showinfo("Sucesso",
            f"Saque realizado!\n\n"
            f"Valor: {formatar_dinheiro(valor)}\n"
            f"Novo saldo: {formatar_dinheiro(clientes[cpf]['saldo'])}"
        )
        
        self.mostrar_menu()
        
    def extrato_cliente(self):
        cpf = validar_cpf(self.entrada_atual)
        
        if cpf is None or cpf not in clientes:
            messagebox.showerror("Erro", "Cliente nao encontrado!")
            self.mostrar_menu()
            return
            
        cliente = clientes[cpf]
        
        # Montar extrato
        extrato = f"EXTRATO - {cliente['nome']}\nCPF: {cpf}\n"
        extrato += "=" * 35 + "\n\n"
        
        if not cliente["extrato"]:
            extrato += "Nenhuma movimentacao registrada."
        else:
            for mov in cliente["extrato"]:
                sinal = "-" if mov["tipo"] == "SAQUE" else "+"
                extrato += f"{mov['data']}\n"
                extrato += f"  {mov['tipo']}: {sinal}{formatar_dinheiro(mov['valor'])}\n"
                extrato += f"  Saldo apos: {formatar_dinheiro(mov['saldo_apos'])}\n\n"
                
        extrato += "=" * 35 + "\n"
        extrato += f"SALDO ATUAL: {formatar_dinheiro(cliente['saldo'])}"
        
        messagebox.showinfo("Extrato", extrato)
        self.mostrar_menu()
        
    # ========================================
    # INICIAR APLICACAO
    # ========================================
    
    def run(self):
        self.root.mainloop()

# ========================================
# MAIN
# ========================================
if __name__ == '__main__':
    app = MiniCaixaApp()
    app.run()
