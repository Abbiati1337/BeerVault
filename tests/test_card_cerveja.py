from components.card_cerveja import montar_card_html
from models.cerveja import Cerveja


def cerveja_exemplo() -> Cerveja:
    return Cerveja(
        id_cerveja=1, nome="<b>teste", cervejaria="wals", estilo="Stout",
        pais="Brasil", teor_alcoolico=8.0, ibu=35, nota=None,
        observacoes="Boa com chocolate", compraria_novamente="Sempre",
    )


def test_card_escapa_o_nome():
    assert "<b>" not in montar_card_html(cerveja_exemplo())


def test_card_sem_nota_fica_apagado():
    assert "beer-card-nota-vazia" in montar_card_html(cerveja_exemplo())


def test_card_da_colecao_nao_mostra_observacoes():
    assert "Boa com chocolate" not in montar_card_html(cerveja_exemplo())


def test_card_da_ficha_mostra_detalhes():
    html = montar_card_html(cerveja_exemplo(), ficha=True)
    assert "Boa com chocolate" in html
    assert "Brasil" in html


def test_card_da_ficha_sem_observacoes_esconde_o_bloco():
    cerveja = cerveja_exemplo()
    cerveja.observacoes = ""
    html = montar_card_html(cerveja, ficha=True)
    assert "Observações" not in html