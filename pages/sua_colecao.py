
# ============================
# IMPORTAÇÕES
# ============================

import streamlit as st

from database import connection as db
from services import cerveja_service

# ============================
# CONFIGURAÇÃO DA PÁGINA
# ============================

st.set_page_config(
    page_title="BeerVault",
    page_icon="🍺",
    layout="wide"
)

# ============================
# BANCO DE DADOS
# ============================

db.criar_banco()

cervejas = db.listar_cervejas_objetos()


# ============================
# ESTILO VISUAL (paleta âmbar/cobre/dourado)
# ============================

with open("assets/style.css") as arquivo_css:
    st.markdown(f"<style>{arquivo_css.read()}</style>", unsafe_allow_html=True)

# ============================
# PREPARAÇÃO DOS DADOS
# ============================

st.title("🍺 BeerVault")


if st.session_state.get("cadastro_realizado", False):
    st.success("🍺 Cerveja cadastrada com sucesso!")
    st.session_state["cadastro_realizado"] = False


if st.session_state.get("edicao_realizada", False):
    st.success("🍺 Cerveja atualizada com sucesso!")
    st.session_state["edicao_realizada"] = False


if st.session_state.get("exclusao_realizada", False):
    st.success("Cerveja excluída com sucesso!")
    st.session_state["exclusao_realizada"] = False

st.caption("Gerenciador de Coleção de Cervejas")

st.write(
    """
    Bem-vindo ao BeerVault!

    Organize sua coleção e registre suas experiências com cervejas.
    """
)

st.divider()

st.header("🍻 Sua coleção\n")
st.caption("Consulte cervejas cadastradas no BeerVault.")


col_busca, col_estilo, col_pais = st.columns(3)

with col_busca:
    busca = st.text_input(
    "🔎 Pesquisar cerveja",
    placeholder = "Nome, cervejaria, estilo ou país",
    key="busca"
)

with col_estilo:
    estilos_cadastrados = {c.estilo for c in cervejas if c.estilo}
    lista_estilos = ["Todos"] + sorted(estilos_cadastrados)

    estilo_selecionado = st.selectbox(
        "🍺 Filtrar por Estilo",
        options=lista_estilos,
        key="filtro_estilo"
    )

with col_pais:
    paises_cadastrados = {c.pais for c in cervejas if c.pais and str(c.pais).strip() != ""}
    lista_paises = ["Todos"] + sorted(paises_cadastrados)

    pais_selecionado = st.selectbox(
        "🌍 Filtrar por País",
        options=lista_paises,
        key="filtro_pais"
    )



# ============================
# FILTRAGEM
# ============================


busca_normalizada = db.normalizar_texto(busca)

def bate_busca(cerveja):
    return(
        busca_normalizada in db.normalizar_texto(cerveja.nome)
        or busca_normalizada in db.normalizar_texto(cerveja.cervejaria)
        or busca_normalizada in db.normalizar_texto(cerveja.estilo)
        or busca_normalizada in db.normalizar_texto(cerveja.pais or "")
    )


cervejas_filtradas = [c for c in cervejas if bate_busca(c)]

if estilo_selecionado != "Todos":
    cervejas_filtradas = [c for c in cervejas_filtradas if c.estilo == estilo_selecionado]

if pais_selecionado != "Todos":
    cervejas_filtradas = [c for c in cervejas_filtradas if c.pais == pais_selecionado]
   


# ============================
# EXIBIÇÃO EM CARDS
# ============================

if cervejas:

    quantidade = len(cervejas_filtradas)

    if quantidade == 0:
        st.info("Nenhuma cerveja encontrada.")
    elif quantidade == 1:
        st.caption(f"Mostrando {quantidade} cerveja.")
    else:
        st.caption(f"Mostrando {quantidade} cervejas.")

    CARDS_POR_LINHA = 4

    for inicio in range (0, len(cervejas_filtradas), CARDS_POR_LINHA):
        linha_de_cervejas = cervejas_filtradas[inicio : inicio + CARDS_POR_LINHA]
        colunas = st.columns(CARDS_POR_LINHA)

        for coluna, cerveja in zip(colunas, linha_de_cervejas):
            with coluna:
                familia = cerveja_service.classificar_familia_estilo(cerveja.estilo)

                classe_css = "beer-card-" + familia.lower().replace("/", "-").replace(" ", "-")
                classe_nota = "beer-card-nota" if cerveja.nota is not None else "beer-card-nota beer-card-nota-vazia"
                
                st.markdown(f"""
                <div class="beer-card {classe_css}">
                <div class="{classe_nota}"><div class="beer-card-nota-valor">{cerveja_service.formatar_nota(cerveja.nota)}</div><div class="beer-stat-label">Nota</div></div>
                    <span class="beer-card-badge">{cerveja_service.escapar_html(cerveja.estilo)}</span>
                    <p class="beer-card-nome">{cerveja_service.escapar_html(cerveja_service.formatar_texto_exibicao(cerveja.nome))}</p>
                    <p class="beer-card-cervejaria">{cerveja_service.escapar_html(cerveja_service.formatar_texto_exibicao(cerveja.cervejaria))}</p>
                    <div class="beer-card-stats">
                        <div>
                            <div class="beer-stat-label">ABV</div>
                            <div class="beer-stat-valor">{cerveja_service.formatar_abv(cerveja.teor_alcoolico)}</div>
                        </div>
                        <div>
                            <div class="beer-stat-label">IBU</div>
                            <div class="beer-stat-valor">{cerveja_service.formatar_ibu(cerveja.ibu)}</div>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)

                if st.button("Ver ficha", key=f"ver_{cerveja.id}", use_container_width=True):
                    st.session_state["id_cerveja_selecionada"] = cerveja.id
                    st.switch_page ("pages/ficha_cerveja.py")

    
else:
    st.write("🍻 Sua coleção ainda está vazia.")