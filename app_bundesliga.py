import streamlit as st
import pandas as pd

# Configuração da Página
st.set_page_config(page_title="Sistema de Análise Bundesliga", layout="wide")

st.title("🛡️ Filtro de Equilíbrio & Desdobramento")
st.markdown("---")

# --- ENTRADA DE DADOS ---
with st.sidebar:
    st.header("Configurações do Script")
    peso_forma = st.slider("Peso Forma Atual (%)", 0, 100, 50)
    peso_h2h = 100 - peso_forma
    reducao_desfalque = 0.15 # Seus 15% de redução padrão

st.subheader("Análise do Confronto")
col1, col2, col3 = st.columns(3)

with col1:
    time_casa = st.text_input("Time da Casa")
    odd_casa = st.number_input("Odd Casa", min_value=1.01, value=2.50)
    desfalque_casa = st.checkbox("Desfalque Importante (Casa)")

with col2:
    odd_empate = st.number_input("Odd Empate", min_value=1.01, value=3.20)

with col3:
    time_fora = st.text_input("Time de Fora")
    odd_fora = st.number_input("Odd Fora", min_value=1.01, value=2.80)
    desfalque_fora = st.checkbox("Desfalque Importante (Fora)")

# --- LÓGICA DE CÁLCULO ---
def calcular_probabilidade():
    # Cálculo simplificado de força baseado nas odds (Inversa da Odd)
    forca_casa = (1 / odd_casa) * (1 - reducao_desfalque if desfalque_casa else 1)
    forca_fora = (1 / odd_fora) * (1 - reducao_desfalque if desfalque_fora else 1)
    
    # Diferença de equilíbrio
    diferenca = abs(forca_casa - forca_fora)
    
    # Filtro de Equilíbrio (Sua regra de Ouro)
    e_equilibrado = 3.10 <= odd_empate <= 3.45 and diferenca <= 0.15
    
    return diferenca, e_equilibrado

dif, status = calcular_probabilidade()

# --- RESULTADO ---
st.markdown("---")
if status:
    st.success(f"✅ JOGO ENCONTRADO: {time_casa} x {time_fora} está na Zona de Equilíbrio!")
    st.write(f"Diferença de Força Calculada: {dif:.4f}")
else:
    st.warning("⚠️ Jogo fora dos parâmetros de equilíbrio para empate.")

# --- BOTÃO DE DESDOBRAMENTO (Simulação) ---
if st.button("Gerar Desdobramento Pr pré-jogo"):
    st.info("Executando algoritmo de Backtracking com filtros ativos...")
    # Aqui entraria a sua lógica de combinações filtradas
    st.write("Arquivo pronto para conferência local.")
