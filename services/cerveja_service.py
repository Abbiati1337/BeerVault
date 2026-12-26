import html
import re
import string
import unicodedata

from models.cerveja import Cerveja

# ============================
# REGRAS DE NEGÓCIO: CERVEJA
# ============================

def validar_cadastro(cerveja: Cerveja) -> list[str]:
    """
    Valida os campos obrigatórios de cadastro de cerveja.
    Recebe um objeto Cerveja e retorna uma lista de nomes
    de campos que estão faltando.
    Lista vazia significa que o cadastro é válido.
    """

    campos_faltando = []

    if cerveja.nome.strip() == "":
        campos_faltando.append("Nome da Cerveja")

    if cerveja.cervejaria.strip() == "":
        campos_faltando.append("Nome da Cervejaria")

    if cerveja.estilo.strip() == "":
        campos_faltando.append("Estilo")

    return campos_faltando

def validar_edicao(cerveja: Cerveja) -> list[str]:
    """
    Valida os campos obrigatórios ao editar uma cerveja existente.
    Hoje usa a mesma regra do cadastro, mas existe como função
    própria para permitir regras diferentes no futuro.
    (ex: campos adicionais obrigatórios só na edição)
    """

    return validar_cadastro(cerveja)



# ============================
# CLASSIFICAÇÃO DE ESTILO (família visual)
# ============================

FAMILIAS_DE_ESTILO: dict[str, list[str]] = {
    "IPA": ["ipa", "pale ale", "apa", "dipa", "neipa"],
    "Lager": ["lager", "pilsen", "pils", "pilsner", "helles"],
    "Escura": ["stout", "porter", "bock", "doppelbock"],
    "Trigo/Belga": ["witbier", "weiss", "hefeweizen", "weizen", "belgian", "belga", "trigo", "dubbel", "tripel", "quadrupel"],
    "Acida": ["sour", "gose", "fruited", "frutada", "lambic"],
}

FAMILIA_POR_ESTILO: dict[str, str] = {
    # IPA
    "American IPA": "IPA",    
    "New England IPA (NEIPA)": "IPA",
    "Double IPA (DIPA)": "IPA",
    "Session IPA": "IPA",
    "English IPA": "IPA",
    "American Pale Ale (APA)": "IPA",
    # Lager
    "Pilsen (Pilsner)": "Lager",
    "American Lager": "Lager",
    "Munich Helles": "Lager",
    "Vienna Lager": "Lager",
    # Escuras
    "Stout": "Escura",
    "Imperial Stout": "Escura",
    "Milk Stout": "Escura",
    "Porter": "Escura",
    "Baltic Porter": "Escura",
    "Bock": "Escura",
    "Doppelbock": "Escura",
    # Trigo e belgas
    "Witbier": "Trigo/Belga",
    "Weissbier": "Trigo/Belga",
    "Hefeweizen": "Trigo/Belga",
    "Belgian Blond Ale": "Trigo/Belga",
    "Belgian Dubbel": "Trigo/Belga",
    "Belgian Tripel": "Trigo/Belga",
    "Belgian Quadrupel": "Trigo/Belga",
    "Belgian Golden Strong Ale": "Trigo/Belga",
    # Ácidas
    "Sour Ale": "Acida",
    "Gose": "Acida",
    "Lambic": "Acida",
    # Outros
    "Blonde Ale": "Outros",
    "Amber Ale": "Outros",
    "Brown Ale": "Outros",
    "Saison": "Outros",
    "Barleywine": "Outros",
}

ESTILOS_CONHECIDOS: list[str] = list(FAMILIA_POR_ESTILO)


def preparar_opcoes_estilo(atual: str | None = None) -> tuple[list[str], int | None]:
    """
    Prepara as opções do seletor de estilo.
    Devolve (opções, índice a pré-selecionar).

    - Sem estilo atual (cadastro): devolve a lista e None.
    - Estilo conhecido, ignorando maiúsculas: pré-seleciona o da lista.
    - Estilo fora da lista (cerveja antiga): acrescenta ao fim e o pré-seleciona.
    """

    opcoes = list(ESTILOS_CONHECIDOS)

    if atual is None or atual.strip() == "":
        return opcoes, None

    atual = atual.strip()
    opcoes_normalizadas = [opcao.casefold() for opcao in opcoes]

    if atual.casefold() in opcoes_normalizadas:
        return opcoes, opcoes_normalizadas.index(atual.casefold())

    opcoes.append(atual)
    return opcoes, len(opcoes) - 1

def classificar_familia_estilo(estilo: str) -> str:
    """
    Recebe o texto do estilo (conforme digitado) e devolve
    o nome da família visual correspondente.
    Se nenhuma palavra-chave bater, devolve "Outros".
    """

    estilo_normalizado = estilo.lower()

    for familia, palavras_chave in FAMILIAS_DE_ESTILO.items():
        for palavra in palavras_chave:
            padrao = r"\b" + re.escape(palavra)
            if re.search(padrao, estilo_normalizado):
                return familia

    return "Outros"


def formatar_texto_exibicao(texto: str) -> str:
    """
    Capitaliza a primeira letra de cada palavra e força o restante
    para minúsculo (ex: "APA" vira "Apa", "let's hop" vira "Let's Hop").
    """
    return string.capwords(texto)


SEM_INFORMACAO = "—"


def formatar_abv(valor: float | None) -> str:
    """Formata o teor alcoólico para exibição, ou um traço se não foi informado. """
    if valor is None:
        return SEM_INFORMACAO
    return f"{valor:.1f}%"


def formatar_ibu(valor: int | None) -> str:
    """Formata o IBU para exibição, ou um traço se não for informado"""
    if valor is None:
        return SEM_INFORMACAO
    return str(valor)


def formatar_nota(valor: float | None) -> str:
    """Formata a nota para exibição, ou um traço se não for informada"""
    if valor is None:
        return SEM_INFORMACAO
    return f"{valor:.1f}"


def escapar_html(texto: str | None) -> str:
    """Torna um texto seguro para inserir em HTML."""
    return html.escape(texto or "")


def normalizar_pais(texto: str | None) -> str | None:
    """Remove espaços das pontas e devolve None se o país ficar vazio."""
    return (texto or "").strip() or None


def normalizar_texto(texto: str) -> str:

    texto = unicodedata.normalize("NFKD", str(texto))

    return "".join(
        caractere for caractere in texto if not unicodedata.combining(caractere)
    ).lower()