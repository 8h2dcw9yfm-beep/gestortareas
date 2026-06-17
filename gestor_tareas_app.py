"""
Gestor de Tareas - Version Streamlit (con interfaz visual)
Para correrlo: streamlit run gestor_tareas_app.py
"""

import streamlit as st
import json
import os

ARCHIVO = "tareas.json"

st.set_page_config(page_title="Gestor de Tareas", page_icon="✅")


def cargar_tareas():
    """Carga las tareas guardadas en el archivo JSON, si existe."""
    if os.path.exists(ARCHIVO):
        with open(ARCHIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def guardar_tareas(tareas):
    """Guarda la lista de tareas en el archivo JSON."""
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        json.dump(tareas, f, indent=4, ensure_ascii=False)


# Streamlit guarda "estado" entre clics usando session_state,
# por eso cargamos las tareas solo una vez al inicio.
if "tareas" not in st.session_state:
    st.session_state.tareas = cargar_tareas()

st.title("✅ Gestor de Tareas")

# --- Formulario para agregar una tarea nueva ---
with st.form("nueva_tarea", clear_on_submit=True):
    descripcion = st.text_input("Descripción de la tarea")
    col1, col2 = st.columns(2)
    with col1:
        prioridad = st.selectbox("Prioridad", ["Alta", "Media", "Baja"])
    with col2:
        fecha_limite = st.date_input("Fecha límite")
    enviado = st.form_submit_button("Agregar tarea")

    if enviado and descripcion:
        st.session_state.tareas.append({
            "descripcion": descripcion,
            "prioridad": prioridad,
            "fecha_limite": str(fecha_limite),
            "completada": False
        })
        guardar_tareas(st.session_state.tareas)
        st.success("Tarea agregada.")

st.divider()
st.subheader("Tus tareas")

if not st.session_state.tareas:
    st.info("No hay tareas todavía.")
else:
    for i, tarea in enumerate(st.session_state.tareas):
        col1, col2, col3 = st.columns([4, 1, 1])

        with col1:
            if tarea["completada"]:
                texto = f"~~{tarea['descripcion']}~~"
            else:
                texto = f"**{tarea['descripcion']}**"
            st.markdown(f"{texto}  \n{tarea['prioridad']} | Vence: {tarea['fecha_limite']}")

        with col2:
            if not tarea["completada"]:
                if st.button("✅", key=f"completar_{i}"):
                    st.session_state.tareas[i]["completada"] = True
                    guardar_tareas(st.session_state.tareas)
                    st.rerun()

        with col3:
            if st.button("🗑️", key=f"eliminar_{i}"):
                st.session_state.tareas.pop(i)
                guardar_tareas(st.session_state.tareas)
                st.rerun()
