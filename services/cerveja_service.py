import string  
import re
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
    Valida os campos obrigatórios ao editar uma cerveja existenta.
    Hoje usa a mesma regra do cadastro, mas existe como função
    própria para emitir regras diferentes no futuro.
    (ex: campos adicionais obrigatórios só na edição)
    """

    return validar_cadastro(cerveja)



# ============================
# CLASSIFICAÇÃO DE ESTILO (família visual)
# ============================

FAMILIAS_DE_ESTILO: dict[str, list[str]] = {
    "IPA" : ["ipa", "pale ale", "apa", "dipa", "neipa"],
    "Lager" : ["lager", "pilsen", "pils", "pilsner", "helles"],
    "Escura" : ["stout", "porter", "bock", "doppelbock"],
    "Trigo/Belga" : ["witbier", "weiss", "belgian", "belga", "trigo", "dubbel", "tripel", "quadrupel"],
    "Acida" : ["sour", "gose", "fruited", "frutada", "lambic"],
}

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