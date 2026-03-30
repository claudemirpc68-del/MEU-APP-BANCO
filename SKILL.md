---
name: caixa-eletronico-simples
description: >
  Automatiza, orienta e audita sistemas de caixa eletrônico com cadastro de clientes, depósitos, saques e extrato, sempre guiando sobre melhores práticas de interface/interação.
  Use esta skill sempre que o usuário mencionar criação, otimização, diagnóstico ou troubleshooting de sistemas de caixa bancário simulados em Python – incluindo sugestões de menus, usabilidade, validação de inputs e feedback ao usuário (CLI ou GUI).
  Inclua sempre exemplos de como interagir, dicas de experiência do usuário, checklist de usabilidade/acessibilidade e guia visual baseado em ATM profissional.
---

# Skill: Caixa Eletrônico Simples (Python)

Esta skill orienta e automatiza o desenvolvimento, revisão e diagnóstico de sistemas de caixa eletrônico em Python, com foco especial em interação usuário (terminal/CLI ou GUI). Proporciona modelos de menu, validações, feedback informativo e garante segurança/usabilidade profissional, mesmo para leigos.

## Recomendações de Implementação
- Separe a lógica de cadastro, depósito, saque, extrato e manipulação do menu em funções independentes. Use um dicionário para persistir informações dos clientes.
- Implemente verificações robustas para impedir depósitos/saques negativos, bloquear operações fora das regras e tratar toda entrada do usuário.
- Utilize mensagens claras ao usuário e garanta que todos os fluxos de erro sejam tratados sem exceptions não capturadas.
- Faça validação de CPF (somente números, checar duplicidade) e de valores.
- Zele pela clareza do extrato: detalhe todas as movimentações.
- Proponha sempre testes de casos limites, como: saques acima do saldo/limite, exceder número de operações diárias, cadastrar cliente existente, etc.
- Evite repetição de código (crie funções utilitárias).
- Documente as funções com docstrings claras.
- Sugira logs e eventual migração para persistência real.

## Checklist de Casos de Teste
- [ ] Cadastro de cliente já existente
- [ ] Depósito negativo ou zero
- [ ] Saque com valor acima do saldo
- [ ] Saque com valor acima do limite individual
- [ ] Saque excedendo número máximo diário
- [ ] Extrato ao cadastrar cliente novo (deve estar vazio)
- [ ] Seleção de cliente inexistente
- [ ] Estrutura modular e fácil manutenção

## Experiência e Usabilidade
- Menus sempre claros, numerados e com separadores visuais.
- Solicite CPF/valores sempre validando entrada: sem strings vazias, não numéricos ou negativos.
- Dar feedback detalhado ao usuário após cada operação.
- Permitir cancelar operação digitando 'c'/'CANCELAR' a qualquer momento.
- Mensagens sem jargões técnicos, acessíveis até para leigos.
- Use espaçamento/visual separador para melhorar legibilidade.
- Proteja contra "crash": trate exceções e NUNCA encerre abruptamente em erro de input.
- Não exiba dados sensíveis na tela.

---

## Guia Visual para Interface — CLI e GUI (modelo ATM)
**Use sempre uma das abordagens abaixo ao projetar a interface:**

### 1. CLI (Terminal/Console) — Teclado Numérico Simulado (Visual da calculadora ATM)
- Organize teclas numericamente como caixas usando ASCII para simular o painel ATM.
- Botões especiais à direita: Cancelar (vermelho), Corrigir (amarelo), OK (verde), Voltar (laranja).
- Área do visor acima exibe saldo, mensagens, instruções, extrato.
- Feedback imediato, limpa tela se possível após cada operação.
- Entrada do usuário via número ou código do botão.

**Modelo sugerido:**
```
  ==================================
 |  1   |  2   |  3   | [CANCEL]   |
 |  4   |  5   |  6   | [CORRIGE]  |
 |  7   |  8   |  9   |   [OK]     |
 |      0      | [<< VOLTAR]       |
  ==================================
```
Mensagens do sistema aparecem acima do teclado. Utilize, se possível, cores ANSI para realçar botões (vermelho, verde, amarelo, laranja).

#### Exemplo em Python (CLI):
```python
import os

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def mostrar_teclado():
    print("  ==================================")
    print(" |  1   |  2   |  3   | [CANCEL]   |")
    print(" |  4   |  5   |  6   | [CORRIGE]  |")
    print(" |  7   |  8   |  9   |   [OK]     |")
    print(" |      0      | [<< VOLTAR]       |")
    print("  ==================================")

def visor(mensagem):
    print(f"\n==== VISOR =====================\n{mensagem}\n===============================\n")

clear()
visor("Bem-vindo(a) ao Caixa Eletrônico!")
mostrar_teclado()
print("Digite número, ou escolha ação à direita.")
# ... fluxo do app ...
```

---

### 2. GUI (Tkinter) — Layout ATM Profissional
- Janela principal com visor (label grande no topo) para saldo, mensagens ao usuário, extrato.
- Teclado numérico 3x4 grande (botões 1-9, 0, alinhados em grid).
- À direita, botões de função: Cancelar (vermelho), Corrigir (amarelo), OK (verde), Voltar (laranja), grandes e destacados.
- Cada ação mostra output no visor e retorna ao menu, exceto Cancelar/Sair.

#### Exemplo em Python (GUI Tkinter):
```python
import tkinter as tk
from tkinter import messagebox

def botao_pressionado(valor):
    visor_var.set(visor_var.get() + valor)

def cancelar():
    visor_var.set("")
    messagebox.showinfo("Cancelado", "Operação cancelada!")

def corrigir():
    visor_var.set(visor_var.get()[:-1])

def confirmar():
    entrada = visor_var.get()
    messagebox.showinfo("Confirmado", f"Entrada: {entrada}")
    visor_var.set("")

def voltar():
    visor_var.set("")
    messagebox.showinfo("Voltar", "Voltando ao menu principal...")

root = tk.Tk()
root.title("Caixa Eletrônico - ATM Visual")

visor_var = tk.StringVar()
visor = tk.Label(root, textvariable=visor_var, font=("Arial", 20), bg="white", width=25, height=2, relief="sunken")
visor.grid(row=0, column=0, columnspan=4, pady=10)

botoes = [
    ('1', 1, 0), ('2', 1, 1), ('3', 1, 2),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2),
    ('7', 3, 0), ('8', 3, 1), ('9', 3, 2),
    ('0', 4, 1),
]
for (txt, lin, col) in botoes:
    tk.Button(root, text=txt, width=6, height=2, command=lambda t=txt: botao_pressionado(t)).grid(row=lin, column=col, padx=2, pady=2)

tk.Button(root, text="CANCELAR", width=8, height=2, bg="red", fg="white", command=cancelar).grid(row=1, column=3, padx=8)
tk.Button(root, text="CORRIGIR", width=8, height=2, bg="yellow", command=corrigir).grid(row=2, column=3, padx=8)
tk.Button(root, text="OK", width=8, height=2, bg="green", fg="white", command=confirmar).grid(row=3, column=3, padx=8)
tk.Button(root, text="<< VOLTAR", width=8, height=2, bg="orange", command=voltar).grid(row=4, column=3, padx=8)

root.mainloop()
```

---

## Prompts de exemplo que acionam esta skill
- "Quero caixa eletronico python igual ATM, com teclado de botões."
- "Menu tipo terminal de banco/ATM."
- "Preciso da interface de um caixa eletrônico para cadastro e movimentação de contas."
- "Como faço GUI ATM para caixa eletrônico em Tkinter/PyQt?"
- "Quero terminal de banco fácil de usar para leigo."
- "Me dê exemplo de caixa eletrônico CLI inspirado em calculadora."

## Observações Finais
Sempre explique o porquê das melhores práticas sugeridas, não só o que fazer.
Oriente a interface baseada no layout fornecido, priorizando clareza, separação dos controles e feedback imediato em todas as plataformas.
Avalie sempre se o código ou app desenvolvido entrega experiência inspirada no ATM real: visual, robustez e acessibilidade.

---
