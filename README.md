# MINI CAIXA ATM

Um sistema de Caixa Eletrônico multi-interface inspirado em ATMs reais, com opções de interface em linha de comando (CLI), gráfica (GUI Tkinter) e Web (HTML/JS + Python Flask REST API).

---

## 🖥️ Funcionalidades

- Cadastro de clientes com CPF e nome
- Depósito, saque (com limite diário e por operação)
- Extrato detalhado de movimentações
- Validação e feedback para todas as operações
- Interface CLI (terminal) simulando teclado ATM real
- Interface GUI (Tkinter) com visual ATM para desktop
- Interface WEB moderna acessível pelo navegador (HTML/CSS/JS)
- Backend Python Flask RESTful API para operações bancárias
- Pronta para experimentação, estudos e adaptações

---

## 🚀 Tecnologias Utilizadas

- **Python 3.x**
  - Lógica central do sistema, reuso entre CLI, GUI e backend
- **Flask**
  - API REST que interage com o frontend Web para operações (cadastro, saldo, saque, depósito, extrato)
  - [Flask-CORS](https://flask-cors.readthedocs.io/en/latest/) para permitir integração via navegador/localhost
- **Tkinter**
  - Interface gráfica desktop que simula painel ATM com botões coloridos, teclas e visor
- **HTML5, CSS3 e JavaScript**
  - Criação da interface visual Web (ATM virtual), responsiva e intuitiva
  - Comunicação frontend/backend via fetch/AJAX
- **ANTIGRAVITY& e agentes AI**
  - Suporte à automação, documentação, melhores práticas e geração de código inteligente durante o desenvolvimento
- **Estrutura modular, seguindo orientações do SKILL.md**

---

## 📁 Estrutura do Projeto

```
MINI CAIXA/
├── backend/
│   └── app.py           # backend Flask REST API
├── frontend/
│   └── index.html       # interface web ATM
├── src/
│   ├── cli/
│   │   └── main_cli.py  # CLI ATM (terminal)
│   ├── gui/
│   │   └── main_gui.py  # GUI Tkinter ATM
├── tests/
│   └── test_cases.py    # (roteiro para testes)
├── SKILL.md             # Guia e padrões do projeto
├── LICENSE              # Licença MIT
└── README.md            # Este arquivo
```

---

## ⚡ Como rodar o projeto

### 1. Interface CLI (terminal)
```bash
python src/cli/main_cli.py
```

### 2. Interface GUI (Tkinter)
```bash
python src/gui/main_gui.py
```

### 3. Interface Web (HTML/JS + API Flask)

No terminal:
```bash
pip install flask flask-cors
cd backend
python app.py
```
Em seguida, abra `frontend/index.html` no seu navegador.

---

## 📢 Observações

- Este projeto é um **protótipo didático/científico**, livre para estudo e experimentação, NÃO devendo ser usado em situações reais de movimentação financeira.
- Todos os dados são fictícios e processados apenas em memória (não há persistência real).
- Siga sempre as orientações de interface e experiência presentes no SKILL.md para garantir usabilidade, acessibilidade e fidelidade ao conceito ATM.
- Para publicação, RECOMENDA-SE manter os créditos do autor, do professor inspiração e menção à plataforma ANTIGRAVITY&.

---

## 👨‍💻 Créditos

- Projeto científico/didático SEM FINS COMERCIAIS.
- Desenvolvido por: [Claudemir Pedroso Cubas](https://www.linkedin.com/in/claudemir-pedroso-cubas-b43469226/)
- Com o apoio dos agentes inteligentes da plataforma ANTIGRAVITY& — automação e criatividade via IA no desenvolvimento de soluções.
- Inspiração/professor: Guilherme
- Conceito e interface inspirados em ATM real.

## 📄 Licença
MIT License (consulte LICENSE para detalhes)

---
