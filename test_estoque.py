"""
Testes automatizados para o EstoqueMicro.
"""

import pytest
from src.estoque import (
    adicionar_produto,
    atualizar_quantidade,
    buscar_produto,
    listar_produtos,
    produtos_abaixo_minimo,
    remover_produto,
    valor_total_estoque,
)


def dados_vazios():
    return {"produtos": []}


# ─── Adicionar produto ────────────────────────────────────────────────────────

def test_adicionar_produto_valido():
    """Caminho feliz: adiciona produto com dados corretos."""
    dados = dados_vazios()
    produto = adicionar_produto(dados, "Caneta Azul", 50, 1.99)
    assert produto["nome"] == "Caneta Azul"
    assert produto["quantidade"] == 50
    assert produto["preco"] == 1.99
    assert produto["id"] == 1
    assert len(dados["produtos"]) == 1


def test_adicionar_produto_com_estoque_minimo():
    dados = dados_vazios()
    produto = adicionar_produto(dados, "Papel A4", 10, 25.00, minimo=5)
    assert produto["estoque_minimo"] == 5


def test_adicionar_produto_nome_vazio():
    """Entrada inválida: nome em branco deve lançar exceção."""
    dados = dados_vazios()
    with pytest.raises(ValueError, match="nome do produto não pode ser vazio"):
        adicionar_produto(dados, "   ", 10, 5.00)


def test_adicionar_produto_quantidade_negativa():
    """Entrada inválida: quantidade negativa deve lançar exceção."""
    dados = dados_vazios()
    with pytest.raises(ValueError, match="quantidade não pode ser negativa"):
        adicionar_produto(dados, "Borracha", -1, 0.50)


def test_adicionar_produto_preco_negativo():
    """Entrada inválida: preço negativo deve lançar exceção."""
    dados = dados_vazios()
    with pytest.raises(ValueError, match="preço não pode ser negativo"):
        adicionar_produto(dados, "Lápis", 10, -1.00)


def test_adicionar_produto_estoque_minimo_negativo():
    dados = dados_vazios()
    with pytest.raises(ValueError, match="estoque mínimo não pode ser negativo"):
        adicionar_produto(dados, "Clips", 20, 3.00, minimo=-1)


# ─── IDs únicos ───────────────────────────────────────────────────────────────

def test_ids_incrementais():
    """IDs devem ser únicos e crescentes."""
    dados = dados_vazios()
    p1 = adicionar_produto(dados, "Produto A", 10, 1.00)
    p2 = adicionar_produto(dados, "Produto B", 20, 2.00)
    assert p2["id"] == p1["id"] + 1


# ─── Listar ───────────────────────────────────────────────────────────────────

def test_listar_produtos_vazio():
    dados = dados_vazios()
    assert listar_produtos(dados) == []


def test_listar_produtos_varios():
    dados = dados_vazios()
    adicionar_produto(dados, "A", 1, 1.00)
    adicionar_produto(dados, "B", 2, 2.00)
    assert len(listar_produtos(dados)) == 2


# ─── Buscar ───────────────────────────────────────────────────────────────────

def test_buscar_produto_existente():
    dados = dados_vazios()
    produto = adicionar_produto(dados, "Tesoura", 5, 8.50)
    encontrado = buscar_produto(dados, produto["id"])
    assert encontrado is not None
    assert encontrado["nome"] == "Tesoura"


def test_buscar_produto_inexistente():
    """Caso limite: busca de ID que não existe deve retornar None."""
    dados = dados_vazios()
    assert buscar_produto(dados, 999) is None


# ─── Atualizar ────────────────────────────────────────────────────────────────

def test_atualizar_quantidade_valida():
    dados = dados_vazios()
    produto = adicionar_produto(dados, "Cola", 30, 3.00)
    atualizado = atualizar_quantidade(dados, produto["id"], 15)
    assert atualizado["quantidade"] == 15


def test_atualizar_quantidade_negativa():
    """Entrada inválida: não deve aceitar quantidade negativa."""
    dados = dados_vazios()
    produto = adicionar_produto(dados, "Régua", 10, 2.00)
    with pytest.raises(ValueError, match="quantidade não pode ser negativa"):
        atualizar_quantidade(dados, produto["id"], -5)


def test_atualizar_produto_inexistente():
    dados = dados_vazios()
    with pytest.raises(ValueError, match="não encontrado"):
        atualizar_quantidade(dados, 999, 10)


def test_atualizar_quantidade_zero():
    """Caso limite: zerar o estoque deve ser permitido."""
    dados = dados_vazios()
    produto = adicionar_produto(dados, "Fita", 5, 1.50)
    atualizado = atualizar_quantidade(dados, produto["id"], 0)
    assert atualizado["quantidade"] == 0


# ─── Remover ─────────────────────────────────────────────────────────────────

def test_remover_produto_existente():
    dados = dados_vazios()
    produto = adicionar_produto(dados, "Caderno", 10, 12.00)
    resultado = remover_produto(dados, produto["id"])
    assert resultado is True
    assert len(dados["produtos"]) == 0


def test_remover_produto_inexistente():
    """Caso limite: remover ID que não existe deve retornar False."""
    dados = dados_vazios()
    resultado = remover_produto(dados, 999)
    assert resultado is False


# ─── Alertas de estoque baixo ─────────────────────────────────────────────────

def test_alerta_estoque_baixo():
    dados = dados_vazios()
    adicionar_produto(dados, "Caneta", 2, 1.50, minimo=5)
    alertas = produtos_abaixo_minimo(dados)
    assert len(alertas) == 1
    assert alertas[0]["nome"] == "Caneta"


def test_sem_alertas_quando_estoque_ok():
    dados = dados_vazios()
    adicionar_produto(dados, "Lápis", 10, 0.75, minimo=3)
    alertas = produtos_abaixo_minimo(dados)
    assert alertas == []


def test_alerta_estoque_igual_minimo():
    """Caso limite: estoque igual ao mínimo NÃO deve gerar alerta."""
    dados = dados_vazios()
    adicionar_produto(dados, "Grampo", 5, 0.10, minimo=5)
    alertas = produtos_abaixo_minimo(dados)
    assert alertas == []


# ─── Valor total ──────────────────────────────────────────────────────────────

def test_valor_total_estoque():
    dados = dados_vazios()
    adicionar_produto(dados, "Produto X", 10, 5.00)
    adicionar_produto(dados, "Produto Y", 4, 25.00)
    total = valor_total_estoque(dados)
    assert total == pytest.approx(150.00)


def test_valor_total_estoque_vazio():
    dados = dados_vazios()
    assert valor_total_estoque(dados) == 0.0
