# Como Contribuir

Obrigado pelo interesse em contribuir com o **EstoqueMicro**!

## Fluxo de trabalho

1. Faça um fork do repositório
2. Crie uma branch para sua feature: `git checkout -b feature/minha-feature`
3. Faça suas alterações e commits com mensagens descritivas
4. Execute os testes localmente: `pytest`
5. Execute o lint: `ruff check src/ tests/`
6. Abra um Pull Request para a branch `main`

## Padrão de commits

Use mensagens claras e no imperativo:
- `feat: adicionar exportação de estoque em CSV`
- `fix: corrigir cálculo de valor total com desconto`
- `docs: atualizar instruções de instalação no README`
- `test: adicionar teste para produto com nome duplicado`

## Ambiente de desenvolvimento

```bash
git clone https://github.com/seu-usuario/estoque-micro.git
cd estoque-micro
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
```
