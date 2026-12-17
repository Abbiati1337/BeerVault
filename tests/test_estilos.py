import pytest

from services import cerveja_service
from services.cerveja_service import (
    ESTILOS_CONHECIDOS,
    FAMILIA_POR_ESTILO,
    FAMILIAS_DE_ESTILO,
    classificar_familia_estilo,
)

ESTILOS_ORIGINAIS = list(FAMILIA_POR_ESTILO)

@pytest.mark.parametrize("estilo, familia", list(FAMILIA_POR_ESTILO.items()))
def test_familia_declarada_bate_com_a_classificacao_por_palavra_chave(estilo, familia):
    assert classificar_familia_estilo(estilo) == familia


def test_estilos_conhecidos_nao_tem_duplicatas_ignorando_maiusculas():
    assert len({estilo.casefold() for estilo in ESTILOS_CONHECIDOS}) == len(ESTILOS_CONHECIDOS)


def test_familias_declaradas_existem():
    familias_validas = set(FAMILIAS_DE_ESTILO) | {"Outros"}

    assert set(FAMILIA_POR_ESTILO.values()) <= familias_validas


def test_preparar_opcoes_sem_estilo_atual_nao_preseleciona_nada():
    opcoes, indice = cerveja_service.preparar_opcoes_estilo(None)

    assert opcoes == ESTILOS_ORIGINAIS
    assert indice is None


@pytest.mark.parametrize("atual", ["", "   "], ids=["vazio", "so_espacos"])
def test_preparar_opcoes_com_estilo_em_branco_nao_preseleciona_nada(atual):
    opcoes, indice = cerveja_service.preparar_opcoes_estilo(atual)

    assert opcoes == ESTILOS_ORIGINAIS
    assert indice is None


def test_preparar_opcoes_estilo_conhecido_preseleciona_a_posicao_dele():
    opcoes, indice = cerveja_service.preparar_opcoes_estilo("American IPA")

    assert indice is not None
    assert opcoes[indice] == "American IPA"


def test_preparar_opcoes_ignora_maiusculas_e_nao_duplica():
    opcoes, indice = cerveja_service.preparar_opcoes_estilo("american ipa")

    assert indice is not None
    assert opcoes[indice] == "American IPA"
    assert len(opcoes) == len(ESTILOS_ORIGINAIS)


def test_preparar_opcoes_estilo_fora_da_lista_e_acrescentando_no_fim():
    opcoes, indice = cerveja_service.preparar_opcoes_estilo("Estilo Inventado")

    assert opcoes [-1] == "Estilo Inventado"
    assert indice == len(opcoes) - 1


def test_preparar_opcoes_nao_altera_a_lista_original():
    cerveja_service.preparar_opcoes_estilo("Estilo Inventado")

    assert ESTILOS_CONHECIDOS == ESTILOS_ORIGINAIS