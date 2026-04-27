
import streamlit as st
import json
from datetime import datetime, timedelta

now = (datetime.utcnow() - timedelta(hours=3)).strftime("%H:%M")

# DEBUG: Mostrar la hora que ve la app (esto nos ayudará a confirmar)
st.write(f"Debug - Hora actual en la app: {now}")

#usuario-josefina
#contraseña-1234


# 1. Load data
# Cambia 'schedules.json' por 'horarios.json'
with open('schedules.json', 'r') as f:
    data = json.load(f)
st.title("¿Cuando sale el proximo bondi? ")

# 2. User Selection
day_type = st.selectbox("Selecciona el día:", ["Lunes a Viernes", "Sábados", "Domingos/Feriados"])
location = st.selectbox("¿Dónde estás?", ["Estación", "Viplastic"])
mapa_ubicaciones = {
    "Estación": "estacion",
    "Viplastic": "viplastic"
}
# Map UI selection to JSON keys
day_key = {"Lunes a Viernes": "lunes_viernes", "Sábados": "sabados", "Domingos/Feriados": "domingos"}[day_type]
# Crea este diccionario de traducción


# Usa el mapa en lugar de .lower()
loc_key = mapa_ubicaciones[location]
st.write(f"Día seleccionado: {day_key}")
st.write(f"Ubicación seleccionada: {loc_key}")

# 3. Logic to find next buses
now = datetime.now().strftime("%H:%M")


def get_next_buses(schedule_list, current_time):
    # Filter times that are greater than now
    next_buses = [t for t in schedule_list if t > current_time]
    return next_buses[:3] # Get only the first 3

# Display results
st.subheader(f"Próximos bondis saliendo de {location}")
buses = get_next_buses(data[day_key][loc_key], now)

if buses:
    for bus in buses:
        st.success(f"⏰ {bus}")
else:
    st.warning("Ya no hay bondis, loca.")




    