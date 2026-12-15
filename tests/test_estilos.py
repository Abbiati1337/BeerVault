import pytest

from services.cerveja_service import (
    ESTILOS_CONHECIDOS,
    FAMILIA_POR_ESTILO,
    FAMILIAS_DE_ESTILO,
    classificar_familia_estilo,
)


@pytest.mark.parametrize("estilo, familia", list(FAMILIA_POR_ESTILO.items()))
def test_familia_declarada_bate_com_a_classificacao_por_palavra_chave(estilo, familia):
    assert classificar_familia_estilo(estilo) == familia


def test_estilos_conhecidos_nao_tem_duplicatas_ignorando_maiusculas():
    assert len({estilo.casefold() for estilo in ESTILOS_CONHECIDOS}) == len(ESTILOS_CONHECIDOS)


def test_familias_declaradas_existem():
    familias_validas = set(FAMILIAS_DE_ESTILO) | {"Outros"}

    assert set(FAMILIA_POR_ESTILO.values()) <= familias_validas
