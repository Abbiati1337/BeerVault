# 🍺 BeerVault

![Testes](https://github.com/Abbiati1337/BeerVault/actions/workflows/tests.yml/badge.svg)


Gerenciador de coleção de cervejas: registre cada cerveja que você provou, anote suas impressões e consulte tudo numa coleção visual.

> Projeto de estudo e portfólio em Python, aplicado a um hobby: colecionar e avaliar cervejas.


## Funcionalidades

- Cadastro com validação dos campos obrigatórios
- Coleção em cards, coloridos por família de estilo (IPA, Lager, Escura, Trigo/Belga, Ácida e Outros)
- Busca sem distinção de acentos ou maiúsculas, com filtros por estilo e país
- Ficha detalhada com edição e exclusão (com confirmação)
- Nota opcional de 0 a 10, em destaque nos cards e na ficha, como numa carta colecionável
- O app abre na coleção e volta a ela após um novo cadastro
- Seletor de estilos com lista de estilos conhecidos, aceitando também estilos novos digitados
- ABV e IBU opcionais: quando não informados, aparecem como traço (—) nos cards e na ficha


## Telas

![Coleção de cervejas](assets/screenshots/colecao.png)
![Ficha da cerveja](assets/screenshots/ficha.png)
![Novo cadastro](assets/screenshots/cadastro.png)


## Tecnologias

Python · Streamlit · SQLite · pytest

## Como executar

Pré-requisitos: Python (desenvolvido e testado com a versão 3.14) e Git.

```bash
git clone https://github.com/Abbiati1337/BeerVault.git
cd BeerVault

python -m venv .venv

# Windows (PowerShell)
.venv\Scripts\Activate.ps1
# macOS / Linux
source .venv/bin/activate

python -m pip install -r requirements.txt
streamlit run main.py
```

> No Windows, se o PowerShell bloquear a ativação do ambiente (erro dizendo que a execução de scripts foi desabilitada), execute uma vez `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` e tente de novo.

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
├── components/     # partes de interface reutilizadas (card da cerveja)
├── services/       # regras de negócio: validação, estilos e formatação
├── models/         # entidade Cerveja
├── database/       # acesso ao SQLite
├── assets/         # CSS e imagens
├── tests/          # testes automatizados (pytest)
└── .streamlit/     # tema do Streamlit
```

As páginas cuidam da interface, as regras ficam em `services` e todo o SQL fica em `database`. O card é montado por um único componente, usado na coleção e na ficha. Isso permite testar as regras e o card sem abrir a interface, e o banco em um arquivo temporário.

## Decisões técnicas

- **Classificação de estilo por palavra-chave, no início da palavra.** Estilos fora da lista oficial podem ser digitados livremente, então a família do card é inferida por palavras-chave. A busca exige que a palavra comece no início de uma palavra, para que "Japanese Lager" não seja confundida com IPA (por causa do "apa" dentro de "japanese"). O custo: palavras compostas, como "Doppelbock", precisam estar entre as palavras-chave. Um estilo não reconhecido cai em "Outros" (card neutro) em vez de receber uma classificação errada.
- **Tabela de estilos com a família declarada e um teste de consistência** que garante que ela e a classificação por palavras-chave concordam.
- **Campos opcionais (país, nota, ABV e IBU) guardados como `NULL` quando vazios, e não como `0` ou texto substituto.** Evita que uma cerveja sem informação distorça médias e rankings futuros, e deixa a tela distinguir "não informado" (—) de um zero de verdade, como uma cerveja sem álcool.
- **Validação única para cadastro e edição**, com uma função própria para cada fluxo (`validar_edicao` hoje reaproveita `validar_cadastro`), deixando espaço para regras diferentes no futuro sem duplicar código.
- **Cor forte só onde há significado:** cards e ações. Fundo e campos de formulário ficam neutros.
- **Texto digitado é escapado antes de virar HTML**, para não ser interpretado como código.
- **Conexões fechadas mesmo quando há erro**, com `contextlib.closing`.
- **Type hints em todo o projeto** e testes automatizados na camada de serviço.

## Limitações conhecidas

- Um estilo digitado fora da lista é salvo exatamente como foi digitado, então variações (como "ipa" e "American IPA") ainda podem coexistir.
- Aplicação local, de um único usuário, sem autenticação.

## Próximos passos

- Ordenar e agrupar a coleção (por nota, estilo etc.)
- Foto da cerveja no registro
- Conquistas, como nos jogos (primeira cerveja, várias de um mesmo estilo etc.)
- Quadro digital de tampinhas
- Roteiro de degustação com harmonização
- Preenchimento automático de dados da cerveja
- Versão mobile
- Apelidos de estilo, para normalizar o que for digitado

## Licença

Este projeto não tem licença de código aberto. Todos os direitos reservados.