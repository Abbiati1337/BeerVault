# 🍺 BeerVault

![Testes](https://github.com/Abbiati1337/BeerVault/actions/workflows/tests.yml/badge.svg)


Gerenciador de coleção de cervejas artesanais: registre cada cerveja que você provou, anote suas impressões e consulte tudo numa coleção visual.

> Projeto de estudo e portfólio em Python, aplicado a um hobby: cerveja artesanal.


## Funcionalidades

- Cadastro com validação dos campos obrigatórios
- Coleção em cards, coloridos por família de estilo (IPA, Lager, Escura, Trigo/Belga, Ácida e Outros)
- Busca sem distinção de acentos ou maiúsculas, com filtros por estilo e país
- Ficha detalhada com edição e exclusão (com confirmação)
- Nota opcional de 0 a 10


## Telas

![Coleção de cervejas](assets/screenshots/colecao.png)
![Ficha da cerveja](assets/screenshots/ficha.png)
![Novo cadastro](assets/screenshots/cadastro.png)


## Tecnologias

Python  · Streamlit · SQLite · pytest

## Como executar

Pré-requisito: Python (desenvolvido e testado com a versão 3.14) e Git.

```bash
git clone <https://github.com/Abbiati1337/BeerVault.git>
cd BeerVault

python -m venv .venv

# Windows (PowerShell)
.venv\Scripts\Activate.ps1
# macOS / Linux
source .venv/bin/activate

python -m pip install -r requirements.txt
streamlit run main.py
```

O banco de dados é criado automaticamente na primeira execução.

## Testes

```bash
pytest -v
```

## Arquitetura

```
BeerVault/
├── main.py         # navegação entre as páginas
├── pages/          # interface (Streamlit)
├── services/       # regras de negócio: validação, classificação de estilo
├── models/         # entidade Cerveja
├── database/       # acesso ao SQLite
├── assets/         # CSS e imagens
├── tests/          # testes automatizados (pytest)
└── .streamlit/     # tema do Streamlit
```

A interface não contém regra de negócio nem SQL: as páginas chamam os serviços, os serviços trabalham com o modelo, e só a camada `database` conversa com o banco. Isso permite testar as regras sem abrir a interface nem usar um banco real.

## Decisões técnicas

- **Classificação de estilo por palavra-chave, no início da palavra.** O estilo é texto livre, então a família do card é inferida por palavras-chave. A busca exige que a palavra comece no início de uma palavra, para que "Japanese Lager" não seja confundida com IPA (por causa do "apa" dentro de "japanese"). O custo: palavras compostas, como "Doppelbock", precisam estar na lista. Um estilo não reconhecido cai em "Outros" (card neutro) em vez de receber uma classificação errada.
- **Nota opcional guardada como `NULL`, não como `0`.** Evita que uma cerveja sem avaliação distorça médias e rankings futuros.
- **Validação única para cadastro e edição**, com uma função própria para cada fluxo (`validar_edicao` hoje reaproveita `validar_cadastro`), deixando espaço para regras diferentes no futuro sem duplicar código.
- **Cor forte só onde há significado:** cards e ações. Fundo e campos de formulário ficam neutros.
- **Type hints em todo o projeto** e testes automatizados na camada de serviço.

## Limitações conhecidas

- O estilo é texto livre; uma lista de estilos conhecidos evitaria variações de digitação.
- Aplicação local, de um único usuário, sem autenticação.

## Próximos passos

- Medalhas e conquistas
- Quadro digital de tampinhas
- Roteiro de degustação com harmonização
- Preenchimento automático de dados da cerveja
- Versão mobile