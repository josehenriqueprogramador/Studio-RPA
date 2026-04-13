import streamlit as st

# Configuração da página
st.set_page_config(page_title="Meu Studio RPA", layout="wide", page_icon="🤖")

st.title("🛠️ Custom RPA Studio")
st.subheader("Crie seu robô visualmente e exporte o código Python")

# --- Inicialização do Estado do Workflow ---
if 'workflow' not in st.session_state:
    st.session_state.workflow = []

# --- Barra Lateral: Configuração dos Blocos ---
st.sidebar.header("Adicionar Ações")
acao = st.sidebar.selectbox("Escolha uma ação para o robô:", 
                            ["Abrir Site", "Digitar", "Clicar", "Esperar (segundos)"])

if st.sidebar.button("Adicionar ao Fluxo"):
    st.session_state.workflow.append({"acao": acao, "valor": "", "seletor": ""})

if st.sidebar.button("Limpar Tudo"):
    st.session_state.workflow = []
    st.rerun()

# --- Painel Central: Edição do Fluxo ---
st.write("### 📋 Seu Workflow")

if not st.session_state.workflow:
    st.info("Adicione uma ação na barra lateral para começar.")

for i, passo in enumerate(st.session_state.workflow):
    with st.expander(f"Passo {i+1}: {passo['acao']}", expanded=True):
        col1, col2 = st.columns([2, 2])
        
        if passo['acao'] == "Abrir Site":
            passo['valor'] = col1.text_input("URL do Site:", value="https://google.com", key=f"val_{i}")
        
        elif passo['acao'] == "Digitar":
            passo['seletor'] = col1.text_input("Nome (name) do campo:", value="q", key=f"sel_{i}")
            passo['valor'] = col2.text_input("Texto para digitar:", key=f"val_{i}")
            
        elif passo['acao'] == "Clicar":
            passo['seletor'] = col1.text_input("Nome (name) do botão:", value="btnK", key=f"sel_{i}")
            
        elif passo['acao'] == "Esperar (segundos)":
            passo['valor'] = col1.number_input("Segundos:", min_value=1, value=3, key=f"val_{i}")

# --- Geração de Código ---
st.divider()
if st.session_state.workflow:
    if st.button("🚀 Gerar Código Python Profissional"):
        # Cabeçalho do script gerado com as configurações de "dono" da ferramenta
        codigo_final = [
            "import time",
            "from selenium import webdriver",
            "from selenium.webdriver.chrome.options import Options",
            "from selenium.webdriver.common.by import By",
            "",
            "# Configurações de inicialização (Modo Headless para Termux/Servidores)",
            "options = Options()",
            "options.add_argument('--headless')",
            "options.add_argument('--no-sandbox')",
            "options.add_argument('--disable-dev-shm-usage')",
            "",
            "print('Iniciando o robô...')",
            "driver = webdriver.Chrome(options=options)",
            "driver.implicitly_wait(10)",
            ""
        ]
        
        # Loop para converter os blocos visuais em linhas de código
        for p in st.session_state.workflow:
            if p['acao'] == "Abrir Site":
                codigo_final.append(f"print('Abrindo site: {p['valor']}')")
                codigo_final.append(f"driver.get('{p['valor']}')")
            
            elif p['acao'] == "Digitar":
                codigo_final.append(f"print('Digitando no campo {p['seletor']}...')")
                codigo_final.append(f"driver.find_element(By.NAME, '{p['seletor']}').send_keys('{p['valor']}')")
                
            elif p['acao'] == "Clicar":
                codigo_final.append(f"print('Clicando no botão {p['seletor']}...')")
                codigo_final.append(f"driver.find_element(By.NAME, '{p['seletor']}').click()")
                
            elif p['acao'] == "Esperar (segundos)":
                codigo_final.append(f"print('Aguardando {p['valor']} segundos...')")
                codigo_final.append(f"time.sleep({p['valor']})")
            
            codigo_final.append("") # Linha em branco para organizar

        codigo_final.append("print('Automação finalizada com sucesso!')")
        codigo_final.append("driver.quit()")
        
        script_texto = "\n".join(codigo_final)
        
        # Exibe o código gerado para o usuário
        st.subheader("💻 Código Gerado:")
        st.code(script_texto, language='python')
        
        # Botão de download
        st.download_button(
            label="💾 Baixar Script .py",
            data=script_texto,
            file_name="meu_rpa_gerado.py",
            mime="text/x-python"
        )

# Rodapé informativo
st.sidebar.divider()
st.sidebar.caption("Propriedade de Studio-RPA v1.0")
