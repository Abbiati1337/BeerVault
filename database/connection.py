import os
import sqlite3
import unicodedata
from contextlib import closing

from models.cerveja import Cerveja

DATABASE_NAME = "data/beervault.db"


def conectar() -> sqlite3.Connection:
    return sqlite3.connect(DATABASE_NAME)


def criar_banco() -> None:
    os.makedirs(os.path.dirname(DATABASE_NAME), exist_ok=True)
    with closing(conectar()) as conexao:
        cursor = conexao.cursor()
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS cervejas (
                    
            id INTEGER PRIMARY KEY AUTOINCREMENT,                      
            nome TEXT NOT NULL,                   
            cervejaria TEXT NOT NULL,                   
            estilo TEXT NOT NULL,
            pais TEXT,                   
            teor_alcoolico REAL,                   
            ibu INTEGER,                   
            nota REAL,                   
            observacoes TEXT,                   
            compraria_novamente TEXT                   
        )                   
        """)
        conexao.commit()


def inserir_cerveja(cerveja: Cerveja) -> None:
    with closing(conectar()) as conexao:
        cursor = conexao.cursor()

        cursor.execute(
            """
        INSERT INTO cervejas (        
            nome,                   
            cervejaria,                   
            estilo,                
            pais,                   
            teor_alcoolico,                   
            ibu,    
            nota,                   
            observacoes,
            compraria_novamente                                                       
        )  
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
            (
                cerveja.nome,
                cerveja.cervejaria,
                cerveja.estilo,
                cerveja.pais,
                cerveja.teor_alcoolico,
                cerveja.ibu,
                cerveja.nota,
                cerveja.observacoes,
                cerveja.compraria_novamente,
            ),
        )
        conexao.commit()


def editar_cerveja(cerveja: Cerveja) -> int:

    if cerveja.id is None:
        raise ValueError(
            "Não é possível editar uma cerveja que ainda não foi salva (id ausente)."
        )

    with closing(conectar()) as conexao:
        cursor = conexao.cursor()

        cursor.execute(
            """
            UPDATE cervejas
            SET 
                nome = ?,
                cervejaria = ?,
                estilo = ?,
                pais = ?,
                teor_alcoolico = ?,
                ibu = ?,
                nota = ?,
                observacoes = ?,
                compraria_novamente = ?
            WHERE id = ?
        """,
            (
                cerveja.nome,
                cerveja.cervejaria,
                cerveja.estilo,
                cerveja.pais,
                cerveja.teor_alcoolico,
                cerveja.ibu,
                cerveja.nota,
                cerveja.observacoes,
                cerveja.compraria_novamente,
                cerveja.id,
            ),
        )

        linhas_alteradas = cursor.rowcount

        conexao.commit()

        return linhas_alteradas


def normalizar_texto(texto: str) -> str:

    texto = unicodedata.normalize("NFKD", str(texto))

    return "".join(
        caractere for caractere in texto if not unicodedata.combining(caractere)
    ).lower()


def excluir_cerveja(id_cerveja: int) -> int:

    with closing(conectar()) as conexao:
        cursor = conexao.cursor()

        cursor.execute(
            """
        DELETE FROM cervejas
        WHERE id = ?
        """,
            (id_cerveja,),
        )

        linhas_excluidas = cursor.rowcount

        conexao.commit()

        return linhas_excluidas


def listar_cervejas_objetos() -> list[Cerveja]:
    with closing(conectar()) as conexao:
        cursor = conexao.cursor()

        cursor.execute("""
            SELECT
                id, nome, cervejaria, estilo, pais,
                teor_alcoolico, ibu, nota, observacoes, compraria_novamente
            FROM cervejas
        """)

        linhas_do_banco = cursor.fetchall()

        lista_de_objetos = []

        for linha in linhas_do_banco:
            cerveja_objeto = Cerveja(
                id_cerveja=linha[0],
                nome=linha[1],
                cervejaria=linha[2],
                estilo=linha[3],
                pais=linha[4],
                teor_alcoolico=linha[5],
                ibu=linha[6],
                nota=linha[7],
                observacoes=linha[8],
                compraria_novamente=linha[9],
            )

            lista_de_objetos.append(cerveja_objeto)

        return lista_de_objetos


