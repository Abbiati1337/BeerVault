from models.cerveja import Cerveja
from services import cerveja_service


def montar_card_html(cerveja: Cerveja, ficha: bool = False) -> str:
    """Monta o HTML do card, na versão da coleção ou da ficha."""
    familia = cerveja_service.classificar_familia_estilo(cerveja.estilo)
    classe_css = "beer-card-" + familia.lower().replace("/", "-").replace(" ", "-")
    classe_nota = "beer-card-nota"
    if cerveja.nota is None:
        classe_nota += " beer-card-nota-vazia"

    nome = cerveja_service.formatar_texto_exibicao(cerveja.nome)
    cervejaria = cerveja_service.formatar_texto_exibicao(cerveja.cervejaria)
    recompra = ""
    observacoes = ""

    if ficha:
        classe_css += " beer-card-ficha"
        if cerveja.pais:
            cervejaria += f" • {cerveja.pais}"
        recompra = (
            '<div><div class="beer-stat-label">Recompraria</div>'
            f'<div class="beer-stat-valor">{cerveja.compraria_novamente}</div></div>'
        )
        if cerveja.observacoes:
            observacoes = (
                '<div class="beer-card-observacoes">'
                '<div class="beer-card-observacoes-label">📝 Observações</div>'
                '<div class="beer-card-observacoes-texto">'
                f"{cerveja_service.escapar_html(cerveja.observacoes)}</div></div>"
        )

    return (
        f'<div class="beer-card {classe_css}">'
        f'<div class="{classe_nota}">'
        f'<div class="beer-card-nota-valor">{cerveja_service.formatar_nota(cerveja.nota)}</div>'
        '<div class="beer-stat-label">Nota</div></div>'
        f'<span class="beer-card-badge">{cerveja_service.escapar_html(cerveja.estilo)}</span>'
        f'<p class="beer-card-nome">{cerveja_service.escapar_html(nome)}</p>'
        f'<p class="beer-card-cervejaria">{cerveja_service.escapar_html(cervejaria)}</p>'
        '<div class="beer-card-stats">'
        '<div><div class="beer-stat-label">ABV</div>'
        f'<div class="beer-stat-valor">{cerveja_service.formatar_abv(cerveja.teor_alcoolico)}</div></div>'
        '<div><div class="beer-stat-label">IBU</div>'
        f'<div class="beer-stat-valor">{cerveja_service.formatar_ibu(cerveja.ibu)}</div></div>'
        f"{recompra}</div>"
        f"{observacoes}</div>"
    )