
# ============================
# IMPORTAÇÕES
# ============================

import streamlit as st
from database import connection as db
from models.cerveja import Cerveja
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

# ============================
# PREPARAÇÃO DOS DADOS
# ============================

st.title("🍺 BeerVault")

st.caption("Gerenciador de Coleção de Cervejas Artesanais")

st.write(
    """
    Bem-vindo ao BeerVault!

    Organize sua coleção e registre suas experiências com cervejas artesanais.
    """
)

with open("assets/style.css") as arquivo_css:
    st.markdown(f"<style>{arquivo_css.read()}</style>", unsafe_allow_html=True)


st.divider()

st.markdown("## ✍🏻 Novo Cadastro")



        

# ===========================
# CADASTRO DE CERVEJAS
# ===========================


with st.container(border=True):
    with st.form("cadastro_cerveja", clear_on_submit=True):

        coluna_nome_cerveja, coluna_nome_cervejaria = st.columns([1, 1])

        with coluna_nome_cerveja:
            nome_cerveja = st.text_input("Nome da cerveja *", key="nome_cerveja")

        with coluna_nome_cervejaria:
            nome_cervejaria = st.text_input("Nome da cervejaria*", key="nome_cervejaria")

        opcoes_estilo, indice_estilo = cerveja_service.preparar_opcoes_estilo()
        
        estilo = st.selectbox(
            "Qual o estilo desta cerveja?*",
            options=opcoes_estilo,
            index=indice_estilo,
            placeholder="Escolha ou digite um estilo",
            accept_new_options=True,
            key="estilo",
            width=300,
        )

        st.caption("Não achou o estilo? Digite o nome e aperte Enter para confirmar.")
                
        coluna_teor_alcoolico, coluna_pais = st.columns([1, 1])

        with coluna_teor_alcoolico:
            teor_alcoolico = st.number_input(
                "Teor alcóolico (%)?",
                value=None,
                key="teor_alcoolico",
                min_value=0.0,
                max_value=100.0,
                step=0.1,
                format="%.1f"
            )
        with coluna_pais:
            pais = st.text_input("País de origem?", key="pais")

        
        coluna_ibu, coluna_nota = st.columns([1 , 1])
        with coluna_ibu:
            ibu = st.number_input(
                "IBU?",
                value=None,
                key="ibu",
                min_value=0,
                step=1
            )
        with coluna_nota:
            nota = st.number_input(
                "Nota (0 a 10)",
                key="nota",
                min_value=0.0,
                max_value=10.0,
                step=0.5,
                value=None,
                format="%.1f"
                )

        observacoes = st.text_area("Como gostaria de descrever a degustação de hoje?", key="observacoes", width=300)

        st.write("Em quais momentos você gostaria de reencontrar esta cerveja?")
        compraria_novamente = st.radio(
            "Recompraria esta cerveja?",
            ("Sempre", "Em ocasiões especiais", "Nunca"),
            label_visibility="collapsed",
            key="compraria_novamente"
        )

        enviado = st.form_submit_button("Salvar")

        if enviado :
            cerveja_candidata = Cerveja(
                id_cerveja=None,
                nome=nome_cerveja,
                cervejaria=nome_cervejaria,
                estilo=(estilo or "").strip(),
                pais=pais,
                teor_alcoolico=teor_alcoolico,
                ibu=ibu,
                nota=nota,
                observacoes=observacoes,
                compraria_novamente=compraria_novamente
            )

            campos_faltando = cerveja_service.validar_cadastro(cerveja_candidata)

            if not campos_faltando:
                pais_final = (cerveja_candidata.pais or "").strip()
                if pais_final == "":
                    pais_final = "Não Informado"

                cerveja_candidata.pais = pais_final

                db.inserir_cerveja(cerveja_candidata)
            
                st.session_state["cadastro_realizado"] = True
                st.rerun()

            else:

                mensagem = "⚠️ Os campos a seguir devem ser preenchidos: " + ", ".join(campos_faltando) + "."
                st.error(mensagem)        

st.caption("\\* Indica campo obrigatório")

if "cadastro_realizado" in st.session_state and st.session_state["cadastro_realizado"]:
    
    st.success("Cerveja registrada!")
    st.session_state["cadastro_realizado"] = False
