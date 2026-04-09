"""
EstoqueMicro - Controle de Estoque para Microempreendedores
Versão: 1.0.0
"""

import json
import os
from datetime import datetime

ARQUIVO_DADOS = "dados_estoque.json"


def carregar_dados(caminho: str = ARQUIVO_DADOS) -> dict:
    """Carrega os dados do estoque a partir de um arquivo JSON."""
    if os.path.exists(caminho):
        with open(caminho, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"produtos": []}


def salvar_dados(dados: dict, caminho: str = ARQUIVO_DADOS) -> None:
    """Salva os dados do estoque em um arquivo JSON."""
    with open(caminho, "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=2)


def gerar_id(dados: dict) -> int:
    """Gera um ID único para um novo produto."""
    if not dados["produtos"]:
        return 1
    return max(p["id"] for p in dados["produtos"]) + 1


def adicionar_produto(dados: dict, nome: str, quantidade: int, preco: float, minimo: int = 0) -> dict:
    """
    Adiciona um novo produto ao estoque.

    Args:
        dados: Dicionário com os dados do estoque.
        nome: Nome do produto.
        quantidade: Quantidade em estoque.
        preco: Preço unitário.
        minimo: Quantidade mínima antes de alertar (padrão 0).

    Returns:
        O produto criado.

    Raises:
        ValueError: Se os dados forem inválidos.
    """
    nome = nome.strip()
    if not nome:
        raise ValueError("O nome do produto não pode ser vazio.")
    if quantidade < 0:
        raise ValueError("A quantidade não pode ser negativa.")
    if preco < 0:
        raise ValueError("O preço não pode ser negativo.")
    if minimo < 0:
        raise ValueError("O estoque mínimo não pode ser negativo.")

    produto = {
        "id": gerar_id(dados),
        "nome": nome,
        "quantidade": quantidade,
        "preco": preco,
        "estoque_minimo": minimo,
        "criado_em": datetime.now().isoformat(),
    }
    dados["produtos"].append(produto)
    return produto


def listar_produtos(dados: dict) -> list:
    """Retorna todos os produtos do estoque."""
    return dados["produtos"]


def buscar_produto(dados: dict, produto_id: int) -> dict | None:
    """Busca um produto pelo ID."""
    for produto in dados["produtos"]:
        if produto["id"] == produto_id:
            return produto
    return None


def atualizar_quantidade(dados: dict, produto_id: int, nova_quantidade: int) -> dict:
    """
    Atualiza a quantidade de um produto.

    Raises:
        ValueError: Se a quantidade for negativa ou produto não existir.
    """
    if nova_quantidade < 0:
        raise ValueError("A quantidade não pode ser negativa.")
    produto = buscar_produto(dados, produto_id)
    if produto is None:
        raise ValueError(f"Produto com ID {produto_id} não encontrado.")
    produto["quantidade"] = nova_quantidade
    return produto


def remover_produto(dados: dict, produto_id: int) -> bool:
    """
    Remove um produto do estoque pelo ID.

    Returns:
        True se removido, False se não encontrado.
    """
    antes = len(dados["produtos"])
    dados["produtos"] = [p for p in dados["produtos"] if p["id"] != produto_id]
    return len(dados["produtos"]) < antes


def produtos_abaixo_minimo(dados: dict) -> list:
    """Retorna produtos com quantidade abaixo do estoque mínimo."""
    return [p for p in dados["produtos"] if p["quantidade"] < p["estoque_minimo"]]


def valor_total_estoque(dados: dict) -> float:
    """Calcula o valor total do estoque."""
    return sum(p["quantidade"] * p["preco"] for p in dados["produtos"])


# ─── Interface CLI ────────────────────────────────────────────────────────────

def exibir_menu():
    print("\n╔══════════════════════════════════════╗")
    print("║      EstoqueMicro v1.0.0             ║")
    print("║  Controle para Microempreendedores   ║")
    print("╠══════════════════════════════════════╣")
    print("║  1. Adicionar produto                ║")
    print("║  2. Listar produtos                  ║")
    print("║  3. Atualizar quantidade             ║")
    print("║  4. Remover produto                  ║")
    print("║  5. Ver alertas de estoque baixo     ║")
    print("║  6. Ver valor total do estoque       ║")
    print("║  0. Sair                             ║")
    print("╚══════════════════════════════════════╝")


def exibir_produto(produto: dict):
    alerta = " ⚠️  ESTOQUE BAIXO" if produto["quantidade"] < produto["estoque_minimo"] else ""
    print(
        f"  [{produto['id']:>3}] {produto['nome']:<25} "
        f"Qtd: {produto['quantidade']:>5}  "
        f"Preço: R$ {produto['preco']:>8.2f}{alerta}"
    )


def cli():
    dados = carregar_dados()

    while True:
        exibir_menu()
        opcao = input("\nEscolha uma opção: ").strip()

        if opcao == "1":
            print("\n─── Adicionar Produto ───")
            nome = input("Nome do produto: ")
            try:
                quantidade = int(input("Quantidade: "))
                preco = float(input("Preço unitário (R$): "))
                minimo = int(input("Estoque mínimo para alerta (padrão 0): ") or "0")
                produto = adicionar_produto(dados, nome, quantidade, preco, minimo)
                salvar_dados(dados)
                print(f"\n✅ Produto '{produto['nome']}' adicionado com ID {produto['id']}.")
            except ValueError as e:
                print(f"\n❌ Erro: {e}")

        elif opcao == "2":
            print("\n─── Produtos em Estoque ───")
            produtos = listar_produtos(dados)
            if not produtos:
                print("  Nenhum produto cadastrado.")
            else:
                for p in produtos:
                    exibir_produto(p)

        elif opcao == "3":
            print("\n─── Atualizar Quantidade ───")
            try:
                produto_id = int(input("ID do produto: "))
                nova_qtd = int(input("Nova quantidade: "))
                produto = atualizar_quantidade(dados, produto_id, nova_qtd)
                salvar_dados(dados)
                print(f"\n✅ Quantidade de '{produto['nome']}' atualizada para {nova_qtd}.")
            except ValueError as e:
                print(f"\n❌ Erro: {e}")

        elif opcao == "4":
            print("\n─── Remover Produto ───")
            try:
                produto_id = int(input("ID do produto a remover: "))
                removido = remover_produto(dados, produto_id)
                if removido:
                    salvar_dados(dados)
                    print(f"\n✅ Produto ID {produto_id} removido com sucesso.")
                else:
                    print(f"\n❌ Produto ID {produto_id} não encontrado.")
            except ValueError:
                print("\n❌ ID inválido.")

        elif opcao == "5":
            print("\n─── Alertas de Estoque Baixo ───")
            alertas = produtos_abaixo_minimo(dados)
            if not alertas:
                print("  ✅ Todos os produtos estão com estoque adequado.")
            else:
                for p in alertas:
                    print(f"  ⚠️  {p['nome']} — Qtd atual: {p['quantidade']} | Mínimo: {p['estoque_minimo']}")

        elif opcao == "6":
            total = valor_total_estoque(dados)
            print(f"\n  💰 Valor total do estoque: R$ {total:.2f}")

        elif opcao == "0":
            print("\nAté logo! 👋\n")
            break

        else:
            print("\n❌ Opção inválida. Tente novamente.")


if __name__ == "__main__":
    cli()
