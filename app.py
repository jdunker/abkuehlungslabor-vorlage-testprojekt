"""Start: python -m streamlit run app.py"""

import streamlit as st
from modell import temperaturverlauf

st.set_page_config(page_title="Abkühlungslabor", page_icon="🌡️")
st.title("Abkühlungslabor")
st.write("Wie verändert sich die Temperatur eines heißen Getränks mit der Zeit?")
st.caption("Eine vereinfachte Simulation mit konstanter Umgebungstemperatur.")
st.caption("Technischer Probelauf erfolgreich")

start = st.slider("Starttemperatur (°C)", 0, 100, 80)
umgebung = st.slider("Umgebungstemperatur (°C)", 0, 40, 20)
rate = st.slider("Abkühlrate (1/min)", 0.01, 0.20, 0.05, 0.01)
minuten = st.slider("Dauer (Minuten)", 1, 120, 30)

werte = temperaturverlauf(start, umgebung, rate, minuten)
daten = {"Minute": list(range(minuten + 1)), "Temperatur (°C)": werte}

st.metric("Temperatur am Ende", f"{werte[-1]:.1f} °C")
st.line_chart(daten, x="Minute", y="Temperatur (°C)")

if st.checkbox("Wertetabelle anzeigen"):
    st.dataframe(daten, hide_index=True)

with st.expander("Wie funktioniert das Modell?"):
    st.latex(r"T(t) = T_U + (T_0 - T_U) e^{-k t}")
    st.write("T₀: Starttemperatur, Tᵤ: Umgebungstemperatur, k: Rate, t: Minuten.")
    st.write("Bei einer kälteren Starttemperatur zeigt dasselbe Modell eine Erwärmung.")
    st.caption("Das Modell berücksichtigt beispielsweise weder Verdunstung noch wechselnde Umgebungstemperaturen.")
