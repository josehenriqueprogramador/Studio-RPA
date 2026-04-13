import streamlit as st

# Configuração da página para um visual profissional
st.set_page_config(page_title="Meu Studio RPA", layout="wide", page_icon="🤖")

st.title("🛠️ Custom RPA Studio")
st.subheader("Crie seu robô visualmente e exporte o código Python profissional")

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
    st.info("Adicione uma ação na barra lateral para começar a montar seu robô.")

for i, passo in enumerate(st.session_state.workflow):
    with st.expander(f"Passo {i+1}: {passo['acao']}", expanded=True):
        col1, col2 = st.columns([2, 2])
        
        if passo['acao'] == "Abrir Site":
            passo['valor'] = col1.text_input("URL completa do Site:", value="https://", key=f"val_{i}")
        
        elif passo['acao'] == "Digitar":
            passo['seletor'] = col1.text_input("Seletor Técnico (Atributo 'name' no HTML):", placeholder="ex: login", key=f"sel_{i}")
            passo['valor'] = col2.text_input("Texto que o robô deve digitar:", key=f"val_{i}")
            
        elif passo['acao'] == "Clicar":
            passo['seletor'] = col1.text_input("Seletor Técnico (Atributo 'name' do botão):", placeholder="ex: entrar", key=f"sel_{i}")
            
        elif passo['acao'] == "Esperar (segundos)":
            passo['valor'] = col1.number_input("Segundos de pausa:", min_value=1, value=3, key=f"val_{i}")

# --- Geração de Código ---
st.divider()
if st.session_state.workflow:
    if st.button("🚀 Gerar Código Python Sem Erros"):
        # Cabeçalho do script com configurações para rodar em qualquer lugar (Termux, PC, Nuvem)
        codigo_final = [
            "import time",
            "from selenium import webdriver",
            "from selenium.webdriver.chrome.options import Options",
            "from selenium.webdriver.common.by import By",
            "",
            "# Configurações para rodar sem interface gráfica (Obrigatório para Termux/Streamlit)",
            "options = Options()",
            "options.add_argument('--headless')",
            "options.add_argument('--no-sandbox')",
            "options.add_argument('--disable-dev-shm-usage')",
            "",
            "print('Iniciando o navegador...')",
            "driver = webdriver.Chrome(options=options)",
            "driver.implicitly_wait(10)", # Espera até 10s para os elementos aparecerem
            ""
        ]
        
        # Loop para converter os blocos em código real
        for p in st.session_state.workflow:
            # .strip() remove espaços vazios acidentais no início ou fim
            seletor_limpo = p['seletor'].strip() if p['seletor'] else ""
            valor_limpo = str(p['valor']).strip() if p['valor'] else ""

            if p['acao'] == "Abrir Site":
                codigo_final.append(f"print('Navegando para: {valor_limpo}')")
                codigo_final.append(f"driver.get('{valor_limpo}')")
            
            elif p['acao'] == "Digitar":
                codigo_final.append(f"print('Digitando no campo: {seletor_limpo}')")
                codigo_final.append(f"driver.find_element(By.NAME, '{seletor_limpo}').send_keys('{valor_limpo}')")
                
            elif p['acao'] == "Clicar":
                codigo_final.append(f"print('Clicando no botão: {seletor_limpo}')")
                codigo_final.append(f"driver.find_element(By.NAME, '{seletor_limpo}').click()")
                
            elif p['acao'] == "Esperar (segundos)":
                codigo_final.append(f"print('Aguardando {valor_limpo} segundos...')")
                codigo_final.append(f"time.sleep({valor_limpo})")
            
            codigo_final.append("") # Organização visual do código

        codigo_final.append("print('✅ Automação finalizada com sucesso!')")
        codigo_final.append("driver.quit()")
        
        script_texto = "\n".join(codigo_final)
        
        # Exibe o resultado
        st.subheader("💻 Script Python Gerado:")
        st.info("Este código usa seletores 'By.NAME'. Certifique-se de que o site utiliza este atributo.")
        st.code(script_texto, language='python')
        
        # Download do arquivo pronto
        st.download_button(
            label="💾 Baixar meu_rpa.py",
            data=script_texto,
            file_name="meu_rpa.py",
            mime="text/x-python"
        )

# Rodapé
st.sidebar.divider()
st.sidebar.caption("Desenvolvido por Studio-RPA v1.1")
