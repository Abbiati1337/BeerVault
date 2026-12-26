import streamlit as st

# 1. Configuração global (executada apenas uma vez no app)
st.set_page_config(page_title="BeerVault", page_icon="🍺", layout="centered")


with open("assets/style.css", encoding="utf-8") as arquivo_css:
    st.markdown(f"<style>{arquivo_css.read()}</style>", unsafe_allow_html=True)

# 2. Definição das páginas apontando para os arquivos correspondentes
nova_cerveja = st.Page("pages/nova_cerveja.py", title="✨ Novo Cadastro")
sua_colecao = st.Page("pages/sua_colecao.py", title="📚 Sua Coleção", default=True)
ficha_cerveja = st.Page("pages/ficha_cerveja.py", title="📋 Ficha da Cerveja")

# 3. Inicialização do menu de navegação nativo do Streamlit
pg = st.navigation([nova_cerveja, sua_colecao, ficha_cerveja])

# 4. Executa a página que o usuário clicou
pg.run()