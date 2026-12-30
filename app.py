import streamlit as st

from soh import load_data, predict_battery

st.set_page_config(page_title="Batarya Sağlığı", page_icon="🔋", layout="wide")
st.title("🔋 Li-ion Batarya Sağlığı (SoH) Paneli")

df = st.cache_data(load_data)()
if df.empty or df["pil"].nunique() < 2:
    st.error("data/ klasöründe en az iki .mat dosyası olmalı. Önce: python download_data.py")
    st.stop()

battery = st.sidebar.selectbox("Pil", sorted(df["pil"].unique()))
limit = st.sidebar.slider("Uyarı eşiği (SoH %)", 60, 90, 70)

result, mae, baseline = predict_battery(df, battery)
last = result.iloc[-1]

a, b, c = st.columns(3)
a.metric("Son ölçülen SoH", f"%{last['soh']:.1f}")
b.metric("Ortalama tahmin hatası", f"{mae:.2f} puan")
c.metric("Basit ortalama ile hata", f"{baseline:.2f} puan")

if last["tahmin"] < limit:
    st.warning(f"Tahmini SoH %{last['tahmin']:.1f}: eşiğin altında.")
else:
    st.success(f"Tahmini SoH %{last['tahmin']:.1f}: eşiğin üzerinde.")

st.subheader("Gerçek ve tahmin edilen SoH")
st.line_chart(result.set_index("cevrim")[["soh", "tahmin"]])
st.dataframe(result, hide_index=True)
