import streamlit as st
import pandas as pd
import plotly.express as px

from database import load_orders
from agent import run_sweetbot

# CONFIGURACIÓN
st.set_page_config(
    page_title="SweetBot Amartim",
    page_icon="🎂",
    layout="wide"
)

# SIDEBAR
st.sidebar.title("🎂 SweetBot Amartim")

st.sidebar.markdown("""
### Agente Inteligente

Sistema inteligente para:

- Gestión de pedidos
- Cotizaciones
- Recomendaciones
- Atención al cliente
- Dashboard de ventas
""")

# CARGAR PEDIDOS
orders = load_orders()

# HEADER
st.title("🎂 SweetBot Amartim")
st.subheader("Dashboard Inteligente de Gestión")

# KPIs
col1, col2, col3 = st.columns(3)

total_orders = len(orders)

completed = len([
    o for o in orders
    if o["status"] == "completado"
])

pending = len([
    o for o in orders
    if o["status"] == "pendiente"
])

col1.metric("Pedidos", total_orders)
col2.metric("Completados", completed)
col3.metric("Pendientes", pending)

# TABLA Y GRÁFICAS
if orders:

    df = pd.DataFrame(orders)

    st.subheader("📋 Pedidos")

    st.dataframe(df, use_container_width=True)

    status_counts = (
        df["status"]
        .value_counts()
        .reset_index()
    )

    status_counts.columns = [
        "Estado",
        "Cantidad"
    ]

    fig = px.pie(
        status_counts,
        values="Cantidad",
        names="Estado",
        title="Estado de Pedidos"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# CHAT
st.subheader("🤖 Chat Inteligente")

# HISTORIAL
if "messages" not in st.session_state:
    st.session_state.messages = []

# MOSTRAR MENSAJES
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

# INPUT CHAT
prompt = st.chat_input(
    "Escribe tu solicitud..."
)

# NUEVO MENSAJE
if prompt:

    # Guardar mensaje usuario
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    # Mostrar usuario
    with st.chat_message("user"):
        st.markdown(prompt)

    # Respuesta IA
    with st.chat_message("assistant"):

        with st.spinner("SweetBot está pensando..."):

            response = run_sweetbot(prompt)

            st.markdown(response)

    # Guardar respuesta
    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    # Recargar dashboard
    st.rerun()