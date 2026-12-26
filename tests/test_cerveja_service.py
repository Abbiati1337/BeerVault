import pytest

from models.cerveja import Cerveja
from services import cerveja_service


def criar_cerveja(nome="Cerveja Teste", cervejaria="Cervejaria Teste", estilo="IPA"):
    return Cerveja(id_cerveja=None, nome=nome, cervejaria=cervejaria, estilo=estilo)

# ============================
# Validar o cadastro
# ============================

@pytest.mark.parametrize(
    "nome, cervejaria, estilo, esperado",
    [
        ("   ", "Cervejaria X", "IPA", ["Nome da Cerveja"]),
        ("Cerveja X", "   ", "IPA", ["Nome da Cervejaria"]),
        ("Cerveja X", "Cervejaria X", "   ", ["Estilo"]),
        ("\t", "Cervejaria X", "IPA", ["Nome da Cerveja"]),
        ("", "Cervejaria X", "IPA", ["Nome da Cerveja"]),
    ],
    ids=["nome_so_espacos", "cervejaria_so_espacos", "estilo_so_espacos", "nome_so_tab", "sem_nome"],
)
def test_validar_cadastro_campo_so_com_espacos(nome, cervejaria, estilo, esperado):
    cerveja = criar_cerveja(nome=nome, cervejaria=cervejaria, estilo=estilo)

    resultado = cerveja_service.validar_cadastro(cerveja)

    assert resultado == esperado


def test_validar_cadastro_com_campos_preenchidos_retorna_lista_vazia():
    cerveja = criar_cerveja()

    resultado = cerveja_service.validar_cadastro(cerveja)

    assert resultado == []


def test_validar_cadastro_com_tudo_vazio_aponta_os_tres_campos():
    cerveja = criar_cerveja(nome="", cervejaria="", estilo="")

    resultado = cerveja_service.validar_cadastro(cerveja)

    assert resultado == ["Nome da Cerveja", "Nome da Cervejaria", "Estilo"]


def test_validar_edicao_segue_a_mesma_regra_do_cadastro():
    cerveja = criar_cerveja(estilo="")

    assert cerveja_service.validar_edicao(cerveja) == cerveja_service.validar_cadastro(cerveja)

# ============================
# classificar_familia_estilo
# ============================

def test_classificar_estilo_ipa():
    assert cerveja_service.classificar_familia_estilo("American IPA") == "IPA"


def test_classificar_doppelbock_cai_na_familia_escura():
    assert cerveja_service.classificar_familia_estilo("Doppelbock") == "Escura"


def test_classificar_ignora_maiusculas_e_minusculas():
    assert cerveja_service.classificar_familia_estilo("STOUT") == "Escura"


def test_classificar_estilo_desconhecido_cai_em_outros():
    assert cerveja_service.classificar_familia_estilo("Barleywine") == "Outros"

# ============================
# formatar_texto_exibicao
# ============================

def test_formatar_capitaliza_cada_palavra():
    assert cerveja_service.formatar_texto_exibicao("brugse zot blond") == "Brugse Zot Blond"


def test_formatar_forca_o_resto_da_palavra_para_minusculo():
    assert cerveja_service.formatar_texto_exibicao("PILSEN") == "Pilsen"

# ============================
# casos de borda
# ============================


def test_formatar_nao_deixa_letra_maiuscula_depois_de_apostrofo():
    assert cerveja_service.formatar_texto_exibicao("let's hop") == "Let's Hop"


def test_classificar_japanese_lager_nao_vira_ipa():
    assert cerveja_service.classificar_familia_estilo("Japanese Lager") == "Lager"


@pytest.mark.parametrize(
    "valor, esperado",
    [(6.0, "6.0%"), (4.5, "4.5%"), (0.0, "0.0%"), (None, "—")],
    ids=["inteiro", "decimal", "zero_e_valor_real", "sem_informacao"],
)
def test_formatar_abv(valor, esperado):
    assert cerveja_service.formatar_abv(valor) == esperado


@pytest.mark.parametrize(
    "valor, esperado",
    [(23, "23"), (0, "0"), (None, "—")],
    ids=["valor", "zero_e_valor_real", "sem_informacao"],
)
def test_formatar_ibu(valor, esperado):
    assert cerveja_service.formatar_ibu(valor) == esperado


@pytest.mark.parametrize(
    "valor, esperado",
    [(8.5, "8.5"), (10.0, "10.0"), (0.0, "0.0"), (None, cerveja_service.SEM_INFORMACAO)],
)
def test_formatar_nota(valor, esperado):
    assert cerveja_service.formatar_nota(valor) == esperado


@pytest.mark.parametrize(
    "texto, esperado",
    [
        ("Teste <b>negrito", "Teste &lt;b&gt;negrito"),
        ("Malte & Lúpulo", "Malte &amp; Lúpulo"),
        (None, ""),
    ],
)
def test_escapar_html(texto, esperado):
    assert cerveja_service.escapar_html(texto) == esperado


@pytest.mark.parametrize(
    "texto, esperado",
    [
        ("Bélgica", "Bélgica"),
        ("  Bélgica  ", "Bélgica"),
        ("", None),
        ("   ", None),
        (None, None),
    ],
)
def test_normalizar_pais(texto, esperado):
    assert cerveja_service.normalizar_pais(texto) == esperado


def test_normalizar_texto_ignora_acentos_e_maiusculas():
    assert cerveja_service.normalizar_texto("Wäls") == "wals"