
# ============================
# IMPORTAÇÕES
# ============================

import streamlit as st
from database import connection as db
from services import cerveja_service
from models.cerveja import Cerveja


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

with open("assets/style.css") as arquivo_css:
    st.markdown(f"<style>{arquivo_css.read()}</style>", unsafe_allow_html=True)

cervejas = db.listar_cervejas_objetos()


# ============================
# PREPARAÇÃO DOS DADOS
# ============================

st.title("🍺 BeerVault")

st.caption("Gerenciador de Coleção de Cervejas")

st.write(
    """
    Bem-vindo ao BeerVault!

    Organize sua coleção e registre suas experiências com cervejas.
    """
)

st.divider()

st.header("🍺 Consultar cerveja")
st.caption("Escolha uma cerveja da coleção para ver seus detalhes.")

if "id_cerveja_selecionada" in st.session_state:
    id_recebido = st.session_state["id_cerveja_selecionada"]
    
    cerveja = next((c for c in cervejas if c.id == id_recebido), None)
        
    if cerveja is None:
        st.error("Cerveja não encontrada. Ela pode ter sido excluída.")
        st.stop()

else:
    st.info("💡 Por favor, selecione uma cerveja primeiro na página 'Sua Coleção'.")
    st.stop() 

assert cerveja.id is not None

col_editar, col_espaco, col_voltar = st.columns([2, 24, 2]) 

with col_editar:
    if st.button("✏️ Editar", use_container_width=True):
        st.session_state["modo_edicao"] = True

with col_espaco:
    pass

with col_voltar:
    if st.button("⬅️ Voltar", use_container_width=True):
        if "id_cerveja_selecionada" in st.session_state:
            del st.session_state["id_cerveja_selecionada"]
        st.switch_page("pages/sua_colecao.py")


if st.session_state.get("modo_edicao", False):

    with st.form("editar_cerveja"):

        coluna_nome_editado, coluna_cervejaria_editada = st.columns(2)

        with coluna_nome_editado:
            nome_editado = st.text_input(
            "Nome da Cerveja",
            value=cerveja.nome
            )

        with coluna_cervejaria_editada:
            cervejaria_editada = st.text_input(
            "Cervejaria",
            value=cerveja.cervejaria
            )

        coluna_estilo_editado, coluna_pais_editado = st.columns(2)

        opcoes_estilo, indice_estilo = cerveja_service.preparar_opcoes_estilo(cerveja.estilo)

        with coluna_estilo_editado:
            estilo_editado = st.selectbox(
                "Estilo",
                options=opcoes_estilo,
                index=indice_estilo,
                placeholder="Escolha ou digite um estilo",
                accept_new_options=True,
            )

        st.caption("Não achou o estilo? Digite o nome e aperte Enter para confirmar.")

        with coluna_pais_editado:    
            pais_editado = st.text_input(
            "País",
            value=cerveja.pais or ""
            )

        coluna_teor_alcoolico_editado, coluna_ibu_editado = st.columns(2)

        with coluna_teor_alcoolico_editado:
            teor_alcoolico_editado = st.number_input(
            "Teor alcoólico (%)",
            value=cerveja.teor_alcoolico,
            min_value=0.0,
            max_value=100.0,
            step=0.1,
            format="%.1f",
            )

        with coluna_ibu_editado:
            ibu_editado = st.number_input(
            "IBU",
            value=cerveja.ibu,
            min_value=0,
            step=1
            )

        coluna_nota_editada, coluna_observacoes_editada = st.columns(2)

        with coluna_nota_editada:
            nota_editada = st.number_input(
            "Nota (0 a 10)",
            min_value=0.0,
            max_value=10.0,
            step=0.5,
            value=cerveja.nota,
            format="%.1f"
            )

        with coluna_observacoes_editada:
            observacoes_editada = st.text_input(
            "Observações",
            value=cerveja.observacoes
            )

        opcoes_recompra = (
            "Sempre",
            "Em ocasiões especiais",
            "Nunca"
         )

        recompraria_editado = st.radio(
            "Recompraria esta cerveja?",
            opcoes_recompra,
            index=opcoes_recompra.index(cerveja.compraria_novamente)
        )

        coluna_salvar, coluna_cancelar = st.columns(2)

        with coluna_salvar:
            salvar_edicao = st.form_submit_button(
                "Salvar alterações"
            )  

        with coluna_cancelar:
            cancelar_edicao = st.form_submit_button(
                "❌ Cancelar"
            )

        if salvar_edicao:
            cerveja_editada = Cerveja(
                id_cerveja=cerveja.id,
                nome=nome_editado or "",
                cervejaria=cervejaria_editada or "",
                estilo=(estilo_editado or "").strip(),
                pais=cerveja_service.normalizar_pais(pais_editado),
                teor_alcoolico=teor_alcoolico_editado,
                ibu=ibu_editado,
                nota=nota_editada,
                observacoes=observacoes_editada or "",
                compraria_novamente=recompraria_editado
            )

            campos_faltando = cerveja_service.validar_edicao(cerveja_editada)

            if not campos_faltando:
                linhas_alteradas = db.editar_cerveja(cerveja_editada)
                

                if linhas_alteradas > 0:
                    if "id_cerveja_selecionada" in st.session_state:
                        del st.session_state["id_cerveja_selecionada"]

                    st.session_state["modo_edicao"] = False
                    st.session_state["edicao_realizada"] = True
                    st.switch_page("pages/sua_colecao.py")
                else:
                    st.error("Não foi possível salvar. A cerveja pode ter sido excluída.")           


            else:
                mensagem = "⚠️ Os campos a seguir devem ser preenchidos: " + ", ".join(campos_faltando) + "."
                st.error(mensagem)

        if cancelar_edicao:
            st.session_state["modo_edicao"] = False
            st.rerun()

st.markdown("## 📋 Ficha da cerveja")

familia = cerveja_service.classificar_familia_estilo(cerveja.estilo)
classe_css = "beer-card-" + familia.lower().replace("/", "-").replace(" ", "-")
classe_nota = "beer-card-nota" if cerveja.nota is not None else "beer-card-nota beer-card-nota-vazia"

nome_formatado = cerveja_service.formatar_texto_exibicao(cerveja.nome)
cervejaria_formatada = cerveja_service.formatar_texto_exibicao(cerveja.cervejaria)
estilo_formatado = cerveja_service.formatar_texto_exibicao(cerveja.estilo)
linha_cervejaria = cervejaria_formatada
if cerveja.pais:
    linha_cervejaria += f" • {cerveja.pais}"

col_esquerda, col_card, col_direita = st.columns([1, 3, 1])

with col_card:
    st.markdown(f"""
    <div class="beer-card beer-card-ficha {classe_css}">
    <div class="{classe_nota}"><div class="beer-card-nota-valor">{cerveja_service.formatar_nota(cerveja.nota)}</div><div class="beer-stat-label">Nota</div></div>
        <span class="beer-card-badge">{cerveja_service.escapar_html(estilo_formatado)}</span>
        <p class="beer-card-nome">{cerveja_service.escapar_html(nome_formatado)}</p>
        <p class="beer-card-cervejaria">{cerveja_service.escapar_html(linha_cervejaria)}</p>
        <div class="beer-card-stats">
            <div>
                <div class="beer-stat-label">ABV</div>
                <div class="beer-stat-valor">{cerveja_service.formatar_abv(cerveja.teor_alcoolico)}</div>
            </div>
            <div>
                <div class="beer-stat-label">IBU</div>
                <div class="beer-stat-valor">{cerveja_service.formatar_ibu(cerveja.ibu)}</div>
            </div>
            <div>
                <div class="beer-stat-label">Recompraria</div>
                <div class="beer-stat-valor">{cerveja.compraria_novamente}</div>
            </div>
        </div>
        <div class="beer-card-observacoes">
            <div class="beer-card-observacoes-label">📝 Observações</div>
            <div class="beer-card-observacoes-texto">{cerveja_service.escapar_html(cerveja.observacoes)}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    col_vazia, col_botao = st.columns([5, 1])
    with col_botao:
        if st.button("🗑️ Excluir"):
            st.session_state["modo_exclusao"] = True

if st.session_state.get("modo_exclusao", False):
    st.warning("⚠️ Tem certeza que deseja excluir esta cerveja?")

    coluna_confirmar, coluna_cancelar = st.columns(2)

    with coluna_confirmar:
        confirmar_exclusao = st.button("🗑️ Sim, excluir")

    with coluna_cancelar:
        cancelar_exclusao = st.button("❌ Cancelar")

    if confirmar_exclusao:

        linhas_excluidas = db.excluir_cerveja(cerveja.id)

        if linhas_excluidas > 0:
            if "id_cerveja_selecionada" in st.session_state:
                del st.session_state["id_cerveja_selecionada"]

            st.session_state["modo_exclusao"] = False

            st.session_state["exclusao_realizada"] = True
            st.switch_page("pages/sua_colecao.py")

    if cancelar_exclusao:
        st.session_state["modo_exclusao"] = False
        st.rerun()
