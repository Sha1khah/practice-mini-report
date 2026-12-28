"""Mission Control: a made-up spacecraft dashboard. Run: streamlit run app.py"""
import streamlit as st

from mission.data import load_telemetry

st.set_page_config(page_title="Mission Control", page_icon="🚀", layout="wide")
st.title("🚀 Mission Control")
st.caption("All data is made up. Pick a mission and scrub through the days.")

df = load_telemetry()

with st.sidebar:
    st.header("Controls")
    mission = st.selectbox("Mission", sorted(df["mission"].unique()))
    mission_df = df[df["mission"] == mission].sort_values("day")
    day = st.slider("Mission day", int(mission_df["day"].min()), int(mission_df["day"].max()), 1)

today = mission_df[mission_df["day"] == day].iloc[0]
yesterday = mission_df[mission_df["day"] == day - 1]

BANNERS = {"OK": st.success, "WARN": st.warning, "CRITICAL": st.error}
BANNERS[today["status"]](f"Day {day}: status **{today['status']}**")

cols = st.columns(3)
for col, (label, key, unit) in zip(
    cols, [("Fuel", "fuel_pct", "%"), ("Oxygen", "oxygen_pct", "%"), ("Power", "power_kw", " kW")]
):
    delta = None if yesterday.empty else round(today[key] - yesterday.iloc[0][key], 1)
    col.metric(label, f"{today[key]}{unit}", delta)

st.subheader("Telemetry so far")
st.line_chart(mission_df[mission_df["day"] <= day].set_index("day")[["fuel_pct", "oxygen_pct", "power_kw"]])

if st.button("Run systems check"):
    if today["status"] == "OK":
        st.balloons()
        st.toast("All systems go!", icon="✅")
    else:
        st.toast(f"Systems check found a {today['status']} issue", icon="⚠️")

with st.expander("Raw data"):
    st.dataframe(mission_df, width="stretch")
