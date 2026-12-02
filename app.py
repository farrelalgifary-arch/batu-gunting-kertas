import streamlit as st
import random

st.set_page_config(
    page_title="Batu Gunting Kertas",
    page_icon="✊",
    layout="centered"
)

# Judul aplikasi
st.title("✊ Batu Gunting Kertas ✌️")
st.subheader("Lawan Komputer!")
st.write("Pilih salah satu dan coba kalahkan komputer.")

# Inisialisasi skor
if "skor_pemain" not in st.session_state:
    st.session_state.skor_pemain = 0

if "skor_komputer" not in st.session_state:
    st.session_state.skor_komputer = 0

if "hasil" not in st.session_state:
    st.session_state.hasil = None

# Pilihan permainan
pilihan = ["Batu", "Gunting", "Kertas"]
emoji = {
    "Batu": "✊",
    "Gunting": "✌️",
    "Kertas": "✋"
}

st.divider()
st.subheader("Pilih pilihanmu:")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("✊ Batu", use_container_width=True):
        pemain = "Batu"
        komputer = random.choice(pilihan)

        if pemain == komputer:
            hasil = "Seri!"
        elif (pemain == "Batu" and komputer == "Gunting"):
            hasil = "Kamu Menang!"
        else:
            hasil = "Komputer Menang!"

        if hasil == "Kamu Menang!":
            st.session_state.skor_pemain += 1
        elif hasil == "Komputer Menang!":
            st.session_state.skor_komputer += 1

        st.session_state.hasil = (pemain, komputer, hasil)

with col2:
    if st.button("✌️ Gunting", use_container_width=True):
        pemain = "Gunting"
        komputer = random.choice(pilihan)

        if pemain == komputer:
            hasil = "Seri!"
        elif komputer == "Kertas":
            hasil = "Kamu Menang!"
        else:
            hasil = "Komputer Menang!"

        if hasil == "Kamu Menang!":
            st.session_state.skor_pemain += 1
        elif hasil == "Komputer Menang!":
            st.session_state.skor_komputer += 1

        st.session_state.hasil = (pemain, komputer, hasil)

with col3:
    if st.button("✋ Kertas", use_container_width=True):
        pemain = "Kertas"
        komputer = random.choice(pilihan)

        if pemain == komputer:
            hasil = "Seri!"
        elif komputer == "Batu":
            hasil = "Kamu Menang!"
        else:
            hasil = "Komputer Menang!"

        if hasil == "Kamu Menang!":
            st.session_state.skor_pemain += 1
        elif hasil == "Komputer Menang!":
            st.session_state.skor_komputer += 1

        st.session_state.hasil = (pemain, komputer, hasil)

# Menampilkan hasil
if st.session_state.hasil:
    pemain, komputer, hasil = st.session_state.hasil

    st.divider()
    st.subheader("Hasil Permainan")

    c1, c2 = st.columns(2)

    with c1:
        st.metric("Pilihan Kamu", emoji[pemain] + " " + pemain)

    with c2:
        st.metric("Pilihan Komputer", emoji[komputer] + " " + komputer)

    if hasil == "Kamu Menang!":
        st.success("🎉 Selamat! Kamu Menang!")
    elif hasil == "Komputer Menang!":
        st.error("😅 Komputer Menang! Coba lagi!")
    else:
        st.info("🤝 Hasil Seri!")

# Menampilkan skor
st.divider()
st.subheader("🏆 Skor Permainan")

c1, c2 = st.columns(2)

c1.metric("Skor Pemain", st.session_state.skor_pemain)
c2.metric("Skor Komputer", st.session_state.skor_komputer)

# Tombol tambahan
if st.button("🔄 Main Lagi"):
    st.session_state.hasil = None
    st.rerun()

if st.button("Reset Skor"):
    st.session_state.skor_pemain = 0
    st.session_state.skor_komputer = 0
    st.session_state.hasil = None
    st.rerun()

st.divider()
st.caption("Aplikasi PTI 12 | Dibuat menggunakan Python dan Streamlit")
