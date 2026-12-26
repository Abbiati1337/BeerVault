import sqlite3

import pytest

from database import connection as db
from models.cerveja import Cerveja


@pytest.fixture
def banco_teste(tmp_path, monkeypatch):
    monkeypatch.setattr(db, "DATABASE_NAME", str(tmp_path / "teste.db"))
    db.criar_banco()


def cerveja_exemplo() -> Cerveja:
    return Cerveja(
    id_cerveja=None, nome="Teste", cervejaria="Wals", estilo="Stout",
    pais=None, teor_alcoolico=None, ibu=None, nota=0.0,
    observacoes="", compraria_novamente="Sempre",
    )


def test_inserir_e_listar(banco_teste):
    db.inserir_cerveja(cerveja_exemplo())
    cervejas = db.listar_cervejas_objetos()
    assert len(cervejas) == 1
    assert cervejas[0].nome == "Teste"
    assert cervejas[0].pais is None


def test_excluir_cerveja(banco_teste):
    db.inserir_cerveja(cerveja_exemplo())
    cervejas = db.listar_cervejas_objetos()
    id_inserido = cervejas[0].id
    assert id_inserido is not None
    
    linhas_excluidas = db.excluir_cerveja(id_inserido)

    assert linhas_excluidas == 1
    assert len(db.listar_cervejas_objetos()) == 0


def test_fecha_conexao_quando_insercao_falha(banco_teste, monkeypatch):
    conexao = db.conectar()
    monkeypatch.setattr(db, "conectar", lambda: conexao)

    cerveja = cerveja_exemplo()
    cerveja.nome = None # type: ignore

    with pytest.raises(sqlite3.IntegrityError):
        db.inserir_cerveja(cerveja)

    # conexão fechada não aceita mais comandos
    with pytest.raises(sqlite3.ProgrammingError):
        conexao.execute("SELECT 1")


def test_editar_cerveja(banco_teste):
    db.inserir_cerveja(cerveja_exemplo())
    cerveja = db.listar_cervejas_objetos()[0]

    cerveja.nome = "Nome editado"

    linhas_alteradas = db.editar_cerveja(cerveja)

    assert linhas_alteradas == 1
    assert db.listar_cervejas_objetos()[0].nome == "Nome editado"



