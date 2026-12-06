
import streamlit as st
import random

# Pengaturan halaman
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

if "pilihan_komputer" not in st.session_state:
    st.session_state.pilihan_komputer = None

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

        st.session_state.pilihan_komputer = komputer

        if pemain == komputer:
            st.session_state.hasil = "Seri!"
        elif komputer == "Gunting":
            st.session_state.hasil = "Kamu Menang!"
            st.session_state.skor_pemain += 1
        else:
            st.session_state.hasil = "Kamu Kalah!"
            st.session_state.skor_komputer += 1

with col2:
    if st.button("✌️ Gunting", use_container_width=True):
        pemain = "Gunting"
        komputer = random.choice(pilihan)

        st.session_state.pilihan_komputer = komputer

        if pemain == komputer:
            st.session_state.hasil = "Seri!"
        elif komputer == "Kertas":
            st.session_state.hasil = "Kamu Menang!"
            st.session_state.skor_pemain += 1
        else:
            st.session_state.hasil = "Kamu Kalah!"
            st.session_state.skor_komputer += 1

with col3:
    if st.button("✋ Kertas", use_container_width=True):
        pemain = "Kertas"
        komputer = random.choice(pilihan)

        st.session_state.pilihan_komputer = komputer

        if pemain == komputer:
            st.session_state.hasil = "Seri!"
        elif komputer == "Batu":
            st.session_state.hasil = "Kamu Menang!"
            st.session_state.skor_pemain += 1
        else:
            st.session_state.hasil = "Kamu Kalah!"
            st.session_state.skor_komputer += 1

# Menampilkan hasil
if st.session_state.hasil is not None:
    st.divider()
    st.subheader("Hasil Permainan")

    st.write(
        "Komputer memilih:",
        emoji[st.session_state.pilihan_komputer],
        st.session_state.pilihan_komputer
    )

    st.subheader(st.session_state.hasil)

# Menampilkan skor
st.divider()
st.subheader("🏆 Skor")

score1, score2 = st.columns(2)

with score1:
    st.metric("Pemain", st.session_state.skor_pemain)

with score2:
    st.metric("Komputer", st.session_state.skor_komputer)

# Tombol reset
if st.button("🔄 Reset Skor", use_container_width=True):
    st.session_state.skor_pemain = 0
    st.session_state.skor_komputer = 0
    st.session_state.hasil = None
    st.session_state.pilihan_komputer = None
    st.rerun()
