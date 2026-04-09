# Changelog

Todas as mudanças notáveis neste projeto serão documentadas neste arquivo.

O formato segue [Keep a Changelog](https://keepachangelog.com/pt-BR/1.0.0/)
e este projeto adere ao [Versionamento Semântico](https://semver.org/lang/pt-BR/).

---

## [1.0.0] - 2025-01-01

### Adicionado
- Interface CLI interativa com menu numerado
- Cadastro de produtos com nome, quantidade, preço e estoque mínimo
- Listagem de todos os produtos em estoque
- Atualização de quantidade por ID
- Remoção de produto por ID
- Alertas automáticos de estoque abaixo do mínimo
- Cálculo do valor total do estoque
- Persistência local em arquivo JSON (`dados_estoque.json`)
- 18 testes automatizados cobrindo cenários válidos, inválidos e limites
- Linting e formatação com Ruff
- Pipeline de CI com GitHub Actions
