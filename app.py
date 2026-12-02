import random
import streamlit as st

st.set_page_config(
    page_title="Permainan Tebak Kata",
    page_icon="🔤",
    layout="centered",
)

st.title("🔤 Permainan Tebak Kata")
st.subheader("Tebak kata rahasia sebelum kesempatanmu habis!")
st.write("Masukkan tebakanmu di bawah ini dan perhatikan petunjuknya.")

KATA_RAHASIA = [
    {"kata": "PYTHON", "petunjuk": "Bahasa pemrograman populer dengan logo ular."},
    {"kata": "STREAMLIT", "petunjuk": "Library Python untuk membuat aplikasi web interaktif."},
    {"kata": "GITHUB", "petunjuk": "Platform untuk menyimpan kode dan riwayat commit."},
    {"kata": "ALGORITMA", "petunjuk": "Langkah-langkah logis untuk menyelesaikan masalah."},
    {"kata": "DATABASE", "petunjuk": "Tempat terstruktur untuk menyimpan data."},
]
MAX_KESEMPATAN = 5

if "soal" not in st.session_state:
    st.session_state.soal = random.choice(KATA_RAHASIA)
    st.session_state.sisa_kesempatan = MAX_KESEMPATAN
    st.session_state.selesai = False
    st.session_state.pesan = ""

soal_aktif = st.session_state.soal
kata_target = soal_aktif["kata"]

st.info(f"**Petunjuk:** {soal_aktif['petunjuk']} (Panjang kata: **{len(kata_target)} huruf**)")
st.metric("Sisa Kesempatan", st.session_state.sisa_kesempatan)

with st.form("form_tebak_kata", clear_on_submit=True):
    tebakan = st.text_input("Masukkan tebakan kata kamu:").strip().upper()
    kirim = st.form_submit_button("Tebak Kata")

if kirim and not st.session_state.selesai:
    if not tebakan:
        st.session_state.pesan = "warning:Silakan ketik sebuah kata terlebih dahulu."
    elif tebakan == kata_target:
        st.session_state.pesan = f"success:Benar! Kata rahasianya memang **{kata_target}**."
        st.session_state.selesai = True
    else:
        st.session_state.sisa_kesempatan -= 1
        if st.session_state.sisa_kesempatan <= 0:
            st.session_state.pesan = f"error:Kesempatan habis! Kata rahasianya adalah **{kata_target}**."
            st.session_state.selesai = True
        else:
            st.session_state.pesan = f"warning:Tebakan **{tebakan}** belum tepat. Coba lagi!"

if st.session_state.pesan:
    jenis, isi = st.session_state.pesan.split(":", 1)
    if jenis == "success":
        st.success(isi)
    elif jenis == "error":
        st.error(isi)
    else:
        st.warning(isi)

if st.button("Main Lagi / Ganti Kata"):
    st.session_state.soal = random.choice(KATA_RAHASIA)
    st.session_state.sisa_kesempatan = MAX_KESEMPATAN
    st.session_state.selesai = False
    st.session_state.pesan = ""
    st.rerun() 
