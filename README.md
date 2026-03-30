# MEU-APP-BANCO

Um projeto didático de simulação de caixa eletrônico (ATM) moderno, acessível via terminal (CLI), janela gráfica (Tkinter), e web browser (HTML/JS+Flask). Ideal para estudos de programação, portfólio e demonstração de habilidades em interfaces, modularização e boas práticas.
## :rocket: Principais Funcionalidades
- **Acesso via três interfaces:** Terminal, GUI (Tkinter) e Web (Flask).
- Layout inspirado em ATMs reais: visor, teclado numérico, botões de ação, e feedback claro ao usuário.
- Operações bancárias simuladas (extrato, saque, depósito, senha e limites configuráveis).
- Validação e tratamento de erros em todas as interfaces.
- Modularidade: lógica de negócios independente das interfaces (expansível para outras plataformas).
- **Didático, seguro:** Sem movimentação real de dinheiro.
## :computer: Tecnologias Utilizadas
- Python 3
- Tkinter (GUI)
- Flask (Backend Web)
- HTML5, CSS3, JavaScript (Frontend)
- Estrutura de testes em Python
## :gear: Como Executar
### 1. Interface de Terminal (CLI)
```bash
python src/cli/main_cli.py
2. Interface Gráfica (Tkinter - GUI)
python src/gui/main_gui.py
3. Interface Web (Flask)
No terminal:
cd backend
python app.py
Acesse: http://localhost:5000 (http://localhost:5000)  
Edite/veja o frontend em frontend/index.html (faça deploy estático se desejar).
:page_facing_up: Estrutura do Projeto
project-root/
│
├── backend/           # Flask backend para web
│   └── app.py
│
├── frontend/          # Página e scripts web
│   └── index.html
│
├── src/
│   ├── cli/           # Interface de terminal
│   │   └── main_cli.py
│   └── gui/           # Interface gráfica Tkinter
│       └── main_gui.py
│
├── tests/             # Testes automáticos e exemplos
│   └── test_cases.py
│
├── README.md
├── LICENSE
├── SKILL.md           # Especificação de boas práticas e inspiração
└── ...
:scroll: Créditos & Reconhecimentos
Projeto pessoal de Claudemir Pedroso Cubas  
LinkedIn (https://www.linkedin.com/in/claudemirpc68)  
Inspirado pela didática do Prof. Guilherme  
Com apoio criativo e organizacional do agente inteligente ANTIGRAVITY&  
> Este projeto usa inteligência artificial para acelerar produção, validação de boas práticas, documentação e organização do código.
---
:page_with_curl: Licença
MIT License — Livre para fins didáticos, profissionais e pessoais, apenas mantenha os créditos originais.
---
