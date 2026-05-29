# 🛒 GeekStore — Projeto AP2 Automação de Testes

Sistema web de e-commerce desenvolvido com FastAPI e SQLite, acompanhado de uma suíte completa de testes automatizados e pipeline de Integração Contínua (CI).

---

## 🎯 Objetivo

Construir uma suíte de testes ponta a ponta para a aplicação GeekStore e configurar uma esteira de CI no GitHub Actions que:

- Execute testes de Unidade, Integração/DB, Mocks, API, E2E e BDD
- Verifique cobertura de código mínima de **90%**
- Bloqueie código sem qualidade (pipeline falha se a meta não for atingida)

---

## 🧰 Tecnologias Utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python 3.11 | Linguagem principal |
| FastAPI | Framework web (API REST) |
| SQLite | Banco de dados |
| Uvicorn | Servidor ASGI |
| Pytest | Framework de testes |
| pytest-cov | Cobertura de código |
| pytest-mock | Dublês de teste (Mocks) |
| pytest-bdd | Testes de comportamento (BDD/Gherkin) |
| Tavern | Testes de contrato de API (YAML) |
| Selenium | Testes End-to-End (E2E) |
| GitHub Actions | Integração Contínua (CI) |

---

## 📁 Estrutura do Projeto

```
ProjetoAP2-Automacao/
├── .github/
│   └── workflows/
│       └── ci.yml                  # Pipeline de CI
│       └── main.yml                 
├── tests/
│   ├── features/
│   │   └── compra_sucesso.feature  # Cenários BDD (Gherkin)
│   ├── selenium/
│   │   └── test_e2e.py             # Testes End-to-End
│   ├── steps/
│   │   └── test_compra_steps.py    # Step definitions BDD
│   ├── tavern/
│   │   └── test_produtos.tavern.yaml  # Testes de contrato API
│   ├── test_api.py                 # Testes de API (integração)
│   ├── test_db_integration.py      # Testes de integração com banco
│   ├── test_gateway.py             # Testes com Mocks
│   └── test_services.py            # Testes unitários
├── .coveragerc                     # Configuração de cobertura
├── conftest.py                     # Fixtures (banco temporário)
├── database.py                     # Módulo de banco de dados
├── gateway.py                      # Gateway de pagamento (injeção de dependência)
├── index.html                      # Frontend da loja
├── main.py                         # Aplicação FastAPI
├── requirements.txt                # Dependências do projeto
└── services.py                     # Regras de negócio
```

---

## ⚙️ Instalação

```bash
# Clonar o repositório
git https://github.com/anabeatriz1908/ATS-AP2-Projeto-Final
cd ATS-AP2-Projeto-Final

# Criar ambiente virtual (opcional)
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Instalar dependências
pip install -r requirements.txt
```

---

## 🚀 Executar a Aplicação

```bash
# Inicializar o banco de dados
python database.py

# Subir o servidor
uvicorn main:app --host 0.0.0.0 --port 8000
```

Acesse: http://127.0.0.1:8000

---

## 🧪 Executar os Testes

```bash
# Rodar todos os testes com cobertura
pytest --cov=. --cov-config=.coveragerc --cov-report=term-missing --cov-fail-under=90

```

### Rodar testes individualmente

```bash
# Testes unitários
pytest tests/test_services.py

# Testes com Mocks
pytest tests/test_gateway.py

# Testes de integração com banco
pytest tests/test_db_integration.py

# Testes de API
pytest tests/test_api.py

# Testes BDD
pytest tests/steps/

# Testes Tavern (requer app rodando)
pytest tests/tavern/

# Testes E2E Selenium (requer app rodando)
pytest tests/selenium/
```

> ⚠️ Os testes Tavern e Selenium exigem que a aplicação esteja rodando em `http://127.0.0.1:8000`.

---

## 🔄 Pipeline CI (GitHub Actions)

A pipeline (`.github/workflows/ci.yml`) executa automaticamente em todo `push` e `pull_request`:

1. Configura Python 3.11
2. Instala dependências
3. Instala Chrome (para Selenium headless)
4. Inicializa o banco de dados
5. Sobe a aplicação em background
6. Executa toda a suíte de testes com verificação de cobertura ≥ 90%

---

## 📋 Detalhamento dos Testes

| Tipo | Arquivo | Descrição |
|---|---|---|
| Unitário | `test_services.py` | Valida `calcular_desconto` com e sem cupom |
| Mock | `test_gateway.py` | Testa `processar_pedido` com gateway mockado |
| Integração/DB | `test_db_integration.py` | Testa `buscar_produto`, `reduzir_estoque` e endpoint frontend |
| API | `test_api.py` | Testa endpoints (compra com sucesso, sem estoque, produto inexistente) |
| BDD | `compra_sucesso.feature` | Cenários Gherkin: compra com sucesso e compra sem estoque |
| Tavern | `test_produtos.tavern.yaml` | Valida contrato GET /api/produtos (status 200, estrutura JSON) |
| E2E | `test_e2e.py` | Fluxo completo via navegador headless com Selenium |

---

## 🏗️ Decisões de Arquitetura

- **Injeção de Dependência**: `GatewayPagamento` é injetado via `Depends` do FastAPI e como parâmetro em `processar_pedido`, permitindo substituição por Mock nos testes.
- **Banco temporário**: O `conftest.py` define `DB_PATH=test.db` via variável de ambiente, isolando os testes do banco de produção. O arquivo é apagado no teardown.
- **Variável de ambiente `DB_PATH`**: Permite que a aplicação use bancos diferentes conforme o contexto (produção vs. testes).

---

## 👥 Equipe

Nome: Ana Beatriz Silva Santos