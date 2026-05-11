import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium

st.set_page_config(page_title="Irrigation Monitor - Kiptagich", layout="wide")

st.title("🌾 GNSS-R Based Irrigation Scheduling")
st.subheader("Kiptagich Ward - Real-time Soil Moisture Monitoring")

df = pd.read_csv("dummy_data.csv")

with st.expander("📊 View Farm Data"):
    st.dataframe(df)

def get_color(moisture):
    if moisture < 0.30:
        return "red"
    elif moisture < 0.60:
        return "orange"
    else:
        return "green"

df["color"] = df["moisture"].apply(get_color)
df["status"] = df["moisture"].apply(lambda x: "🔴 DRY - Irrigate" if x < 0.30 else "🟢 OK" if x > 0.60 else "🟡 Moderate")

st.subheader("🗺️ Farm Moisture Map")

center_lat = df["lat"].mean()
center_lon = df["lon"].mean()

m = folium.Map(location=[center_lat, center_lon], zoom_start=12)

for _, row in df.iterrows():
    folium.Marker(
        location=[row["lat"], row["lon"]],
        popup=f"<b>{row['farm_name']}</b><br>Moisture: {row['moisture']:.0%}<br>Status: {row['status']}",
        icon=folium.Icon(color=row["color"], icon="tint", prefix="fa")
    ).add_to(m)

st_folium(m, width=700, height=500)

st.subheader("🚨 Irrigation Alerts")

dry_farms = df[df["moisture"] < 0.30]

if len(dry_farms) > 0:
    for _, farm in dry_farms.iterrows():
        st.warning(f"💧 IRRIGATION NEEDED: {farm['farm_name']} (Moisture: {farm['moisture']:.0%})")
    st.info("📱 Alert message would be sent to farmer's phone: 'Your farm needs irrigation today'")
else:
    st.success("✅ No farms need irrigation at this time.")

st.sidebar.header("⚙️ Irrigation Threshold")
st.sidebar.write("Dry threshold: **< 30%** moisture")
st.sidebar.write("Wet threshold: **> 60%** moisture")
st.sidebar.write("📍 Location: Kiptagich Ward")