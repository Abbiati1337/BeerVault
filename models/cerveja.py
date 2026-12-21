## Modelo de entidade: Cerveja ##

class Cerveja:
    """
    Esta Classe representa uma Cerveja dentro do sistema BeerVault
    Ela transforma os dados brutos do banco de dados em um objeto organizado.
    """

    def __init__(
            self,
            id_cerveja: int | None,
            nome: str,
            cervejaria: str,
            estilo: str,
            pais:str | None = None,
            teor_alcoolico: float | None = None,
            ibu:int | None = None,
            nota: float | None = None,
            observacoes: str = "",
            compraria_novamente: str = "Sempre"            
    ) -> None:

            self.id = id_cerveja
            self.nome = nome
            self.cervejaria = cervejaria
            self.estilo = estilo
            self.pais = pais
            self.teor_alcoolico = teor_alcoolico
            self.ibu = ibu
            self.nota = nota
            self.observacoes = observacoes
            self.compraria_novamente = compraria_novamente 

    def __repr__(self) -> str:
        """ Define como a cerveja será exibida quando dermos um print """
        return f"<Cerveja {self.id}: {self.nome} ({self.estilo})>"