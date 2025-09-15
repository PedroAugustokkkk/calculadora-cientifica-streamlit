import streamlit as st
import math

from calculadora import (
    soma, subtracao, multiplicacao, divisao,
    potencia, raiz_quadrada, seno, cosseno, tangente,
    logaritmo_natural, logaritmo_base10, fatorial
)

st.set_page_config(page_title="Calculadora Científica", layout="centered")

st.title("Calculadora Científica")

# --- ENTRADAS DE NÚMERO E RESULTADO ---

if 'resultado' not in st.session_state:
    st.session_state.resultado = 0


col_num1, col_num2 = st.columns(2)
with col_num1:
    num1 = st.number_input("Primeiro número (ou ângulo/valor)", key="num1", format="%g")
with col_num2:
    num2 = st.number_input("Segundo número (para xʸ, +, -, etc.)", key="num2", format="%g")

# --- BOTÕES DE OPERAÇÕES ---

st.divider()

# Operações com DOIS números (binárias)
st.subheader("Operações com dois números")
op_col1, op_col2, op_col3, op_col4, op_col5 = st.columns(5)
if op_col1.button("Somar `+`"):
    st.session_state.resultado = soma(num1, num2)
if op_col2.button("Subtrair `-`"):
    st.session_state.resultado = subtracao(num1, num2)
if op_col3.button("Multiplicar `*`"):
    st.session_state.resultado = multiplicacao(num1, num2)
if op_col4.button("Dividir `/`"):
    st.session_state.resultado = divisao(num1, num2)
if op_col5.button("Potência `$x^y$`"):
    st.session_state.resultado = potencia(num1, num2)

st.divider()

# Operações com UM número (unárias) - Usam o PRIMEIRO número
st.subheader("Operações com um número")
un_col1, un_col2, un_col3, un_col4, un_col5 = st.columns(5)
if un_col1.button("Raiz Quadrada `$ \sqrt{x} $`"):
    st.session_state.resultado = raiz_quadrada(num1)
if un_col2.button("Seno `sin`"):
    st.session_state.resultado = seno(num1)
if un_col3.button("Cosseno `cos`"):
    st.session_state.resultado = cosseno(num1)
if un_col4.button("Tangente `tan`"):
    st.session_state.resultado = tangente(num1)
if un_col5.button("Fatorial `x!`"):
    st.session_state.resultado = fatorial(int(num1)) # Fatorial espera um inteiro

log_col1, log_col2, _, _, _ = st.columns(5)
if log_col1.button("Log Natural `ln`"):
    st.session_state.resultado = logaritmo_natural(num1)
if log_col2.button("Log Base 10 `log₁₀`"):
    st.session_state.resultado = logaritmo_base10(num1)

st.divider()

# --- CONSTANTES ---
st.subheader("Constantes")
const_col1, const_col2, _ = st.columns(3)
if const_col1.button("Inserir Pi (π) no primeiro número"):
    st.session_state.num1 = math.pi
if const_col2.button("Inserir Euler (e) no primeiro número"):
    st.session_state.num1 = math.e


# --- EXIBIÇÃO DO RESULTADO ---
st.header(f"Resultado: {st.session_state.resultado}")

# Adiciona um botão para limpar o resultado
if st.button("Limpar Resultado"):
    st.session_state.resultado = 0
    st.rerun() # Força a página a recarregar com o valor limpo