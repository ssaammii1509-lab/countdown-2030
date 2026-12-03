import streamlit as st
from datetime import datetime, timezone, timedelta

st.set_page_config(page_title="Countdown 24 Sept 2030", page_icon="⏳", layout="centered")

WIB = timezone(timedelta(hours=7))
TARGET_DATE = datetime(2030, 9, 24, 0, 0, 0, tzinfo=WIB)

st.title("⏳ Hitung Mundur Menuju 24 September 2030")
st.caption("Target waktu: 24 September 2030, 00:00:00 WIB")

@st.fragment(run_every=1)
def tampilkan_countdown():
    sekarang = datetime.now(WIB)
    sisa = TARGET_DATE - sekarang

    if sisa.total_seconds() <= 0:
        st.success("🎉 Waktu target (24 September 2030) telah tiba!")
        return

    hari = sisa.days
    jam, sisa_detik = divmod(sisa.seconds, 3600)
    menit, detik = divmod(sisa_detik, 60)

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Hari", f"{hari:,}")
    col2.metric("Jam", f"{jam:02d}")
    col3.metric("Menit", f"{menit:02d}")
    col4.metric("Detik", f"{detik:02d}")

tampilkan_countdown()
