# 📦 EstoqueMicro

[![CI](https://github.com/seu-usuario/estoque-micro/actions/workflows/ci.yml/badge.svg)](https://github.com/seu-usuario/estoque-micro/actions/workflows/ci.yml)
![Versão](https://img.shields.io/badge/versão-1.0.0-blue)
![Python](https://img.shields.io/badge/python-3.11+-green)
![Licença](https://img.shields.io/badge/licença-MIT-lightgrey)

> Controle de estoque simples e eficiente para microempreendedores, via linha de comando.

---

## 🎯 O Problema

Microempreendedores individuais (MEIs) e pequenos comerciantes frequentemente gerenciam seus estoques de forma manual — em papéis, cadernos ou planilhas improvisadas. Isso gera erros, perda de produtos, compras desnecessárias e dificuldade para saber o valor real do que possuem em estoque. A falta de controle pode resultar em prejuízo direto para negócios de baixa margem.

## 💡 A Solução

O **EstoqueMicro** é uma aplicação de linha de comando (CLI) que permite ao microempreendedor cadastrar, consultar, atualizar e remover produtos do estoque com agilidade. Ele também alerta quando um produto está com quantidade abaixo do mínimo configurado e calcula o valor total do estoque.

## 👥 Público-alvo

Microempreendedores individuais, pequenos comerciantes, artesãos, revendedores e qualquer pessoa que precise de um controle básico e funcional de produtos sem necessidade de internet ou sistemas complexos.

---

## ✨ Funcionalidades

- ✅ Cadastrar produtos com nome, quantidade, preço unitário e estoque mínimo
- ✅ Listar todos os produtos em estoque
- ✅ Atualizar a quantidade de um produto pelo ID
- ✅ Remover produtos do estoque
- ✅ Ver alertas de produtos com estoque abaixo do mínimo configurado
- ✅ Calcular o valor total do estoque
- ✅ Persistência automática dos dados em arquivo JSON local

---

## 🛠️ Tecnologias Utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python 3.11+ | Linguagem principal |
| `json` (stdlib) | Persistência de dados |
| `pytest` | Testes automatizados |
| `pytest-cov` | Cobertura de testes |
| `ruff` | Linting e formatação |
| GitHub Actions | Integração Contínua (CI) |

---

## 📁 Estrutura do Projeto

```
estoque-micro/
├── src/
│   ├── __init__.py
│   └── estoque.py          # Lógica principal + CLI
├── tests/
│   ├── __init__.py
│   └── test_estoque.py     # Testes automatizados
├── .github/
│   └── workflows/
│       └── ci.yml          # Pipeline de CI
├── .gitignore
├── CHANGELOG.md
├── CONTRIBUTING.md
├── LICENSE
├── pyproject.toml          # Configuração, versão e dependências
└── README.md
```

---

## 🚀 Instalação

### Pré-requisitos

- Python 3.11 ou superior
- pip

### Passos

```bash
# 1. Clone o repositório
git clone https://github.com/seu-usuario/estoque-micro.git
cd estoque-micro

# 2. (Recomendado) Crie um ambiente virtual
python -m venv .venv
source .venv/bin/activate      # Linux/macOS
.venv\Scripts\activate         # Windows

# 3. Instale o projeto com dependências de desenvolvimento
pip install -e ".[dev]"
```

---

## ▶️ Execução

```bash
python -m src.estoque
```

Você verá o menu interativo:

```
╔══════════════════════════════════════╗
║      EstoqueMicro v1.0.0             ║
║  Controle para Microempreendedores   ║
╠══════════════════════════════════════╣
║  1. Adicionar produto                ║
║  2. Listar produtos                  ║
║  3. Atualizar quantidade             ║
║  4. Remover produto                  ║
║  5. Ver alertas de estoque baixo     ║
║  6. Ver valor total do estoque       ║
║  0. Sair                             ║
╚══════════════════════════════════════╝
```

> Os dados são salvos automaticamente no arquivo `dados_estoque.json` na raiz do projeto.

---

## 🧪 Rodando os Testes

```bash
pytest
```

Para ver a cobertura de código:

```bash
pytest --cov=src --cov-report=term-missing
```

O projeto conta com **18 testes** cobrindo:
- Caminho feliz (uso correto)
- Entradas inválidas (nome vazio, valores negativos)
- Casos limite (estoque zerado, igual ao mínimo, IDs inexistentes)

---

## 🔍 Rodando o Lint

```bash
# Verificar problemas
ruff check src/ tests/

# Verificar formatação
ruff format --check src/ tests/

# Corrigir automaticamente
ruff check --fix src/ tests/
ruff format src/ tests/
```

---

## ⚙️ CI com GitHub Actions

A cada `push` ou `pull_request` para a branch `main`, o GitHub Actions executa automaticamente:

1. Instalação das dependências
2. Lint com Ruff
3. Testes com pytest + cobertura
4. Verificação de formatação

Veja a configuração em `.github/workflows/ci.yml`.

---

## 📌 Versão Atual

**1.0.0** — Veja o histórico completo em [CHANGELOG.md](CHANGELOG.md)

---

## 👤 Autor

**Seu Nome**  
[GitHub](https://github.com/seu-usuario) · [seu@email.com](mailto:seu@email.com)

---

## 🔗 Repositório

[https://github.com/seu-usuario/estoque-micro](https://github.com/seu-usuario/estoque-micro)

---

## 📄 Licença

Este projeto está licenciado sob a [MIT License](LICENSE).
