import base64
from datetime import datetime, timedelta, timezone
from pathlib import Path
import random
import streamlit as st

st.set_page_config(
    page_title="Bismillah Menuju Akad • 24 Sept 2030",
    page_icon="💍",
    layout="wide",
    initial_sidebar_state="collapsed",
)

WIB = timezone(timedelta(hours=7))
START_DATE = datetime(2026, 8, 1, 0, 0, 0, tzinfo=WIB)
TARGET_DATE = datetime(2030, 9, 24, 0, 0, 0, tzinfo=WIB)

BASE_DIR = Path(__file__).parent

# 4 FOTO UTAMA (TIDAK DIUBAH)
FOTO_UTAMA = [
    (
        "foto1",
        ["Foto1.jpeg", "Foto1.jpg", "foto1.jpeg", "foto1.jpg"],
        "first date pertama kali di tanah rantauu",
    ),
    (
        "foto2",
        ["Foto2.jpeg", "Foto2.jpg", "foto2.jpeg", "foto2.jpg"],
        "akhirnya bisa tamat bareng",
    ),
    (
        "foto3",
        ["Foto3.jpeg", "Foto3.jpg", "foto3.jpeg", "foto3.jpg"],
        "healing after work",
    ),
    (
        "foto4",
        ["Foto4.jpeg", "Foto4.jpg", "foto4.jpeg", "foto4.jpg"],
        "jalan jalan lagi",
    ),
]

# FOTO PROSES DARI AWAL SAMPAI SEKARANG (Chapter 01 s.d. Chapter 12)
FOTO_PROSES_CHAPTERS = [
    (
        "foto5",
        ["Foto5.jpeg", "Foto5.jpg", "foto5.jpeg", "foto5.jpg"],
        "Chapter 01 • Awal Jadian",
        "Hari pertama kenalan dan kenal di praktkum labor",
    ),
    (
        "foto6",
        ["Foto6.jpeg", "Foto6.jpg", "foto6.jpeg", "foto6.jpg"],
        "Chapter 02 • Cerita Baru dimulai",
        "Jalan jalan ke gunung padang, siaapa sangka malamnya??",
    ),
    (
        "foto7",
        ["Foto7.jpeg", "Foto7.jpg", "foto7.jpeg", "foto7.jpg"],
        "Chapter 03 • HMMM",
        "Ada yg ajak foto tapi blm jadiann ??!!",
    ),
    (
        "foto8",
        ["Foto8.jpeg", "Foto8.jpg", "foto8.jpeg", "foto8.jpg"],
        "Chapter 04 • First Date",
        "Jalan Jalan sambil Photoboxx",
    ),
    (
        "foto9",
        ["Foto9.jpeg", "Foto9.jpg", "foto9.jpeg", "foto9.jpg"],
        "Chapter 05 • Jalan Jalan",
        "First Time jalan jalan keluar kota ??, kiw kiw",
    ),
    (
        "foto10",
        ["Foto10.jpeg", "Foto10.jpg", "foto10.jpeg", "foto10.jpg"],
        "Chapter 06 • Proses sudah dimulai",
        "Ntah sempro ntah semhas, tpi selamatt",
    ),
    (
        "foto11",
        ["Foto11.jpeg", "Foto11.jpg", "foto11.jpeg", "foto11.jpg"],
        "Chapter 07 • Bergantian",
        "Giliran si Cowo Seminar",
    ),
    (
        "foto12",
        ["Foto12.jpeg", "Foto12.jpg", "foto12.jpeg", "foto12.jpg"],
        "Chapter 08 • Cerita di Kampus Hampir Berakhir",
        "Finally Lina telah menyelesaikan S.T",
    ),
    (
        "foto13",
        ["Foto13.jpeg", "Foto13.jpg", "foto13.jpeg", "foto13.jpg"],
        "Chapter 09 • Cerita di Kampus Hampir Berakhir",
        "Finally Sami pun telah menyelesaikan S.T",
    ),
    (
        "foto14",
        ["Foto14.jpeg", "Foto14.jpg", "foto14.jpeg", "foto14.jpg"],
        "Chapter 10 • Foto Sebelum Wisuda",
        "Anjayyy siapa sangka bisa bertoga bareng",
    ),
    (
        "foto15",
        ["Foto15.jpeg", "Foto15.jpg", "foto15.jpeg", "foto15.jpg"],
        "Chapter 11 • Sampai di Titik Ini",
        "Finally, We did it",
    ),
    (
        "foto12_utama",
        ["Foto3.jpeg", "Foto3.jpg", "foto3.jpeg", "foto3.jpg", "Foto16.jpeg", "Foto16.jpg"],
        "Chapter 12 • perjalanan baru dimulai",
        "Perjalanan baru dimulai, semoga langkah makin bagus kedepannya",
    ),
]

CELOTEHAN_ACAK = [
    "Bismillah, nabung pelan-pelan biar pas hari H nggak perlu jual ginjal.",
    "Kalau ada yang nanya 'kapan nyusul?', tunjukkin aja layar ini—biar mereka yang hitung mundur.",
    "Cinta itu manis, tapi cicilan yang lunas sebelum akad jauh lebih menenangkan. Bismillah!",
    "Semoga sabar kita seluas samudra, dan rezeki kita mengalir deras menuju hari yang diridai.",
    "Latihan bilang 'saya terima nikahnya' mulai sekarang—biar nggak grogi pas depan penghulu.",
    "Dari ruang lab, drama seminar, sampai rantau—ternyata kamu tetap jadi favorit utama.",
    "Mode hemat boleh aktif, tapi mode sayang ke kamu nggak pernah kenal tanggal tua.",
]


def get_base64_image(file_path: Path):
    if not file_path.exists() or not file_path.is_file():
        return None
    ext = file_path.suffix.lower().lstrip(".")
    mime = "jpeg" if ext in ("jpg", "jpeg") else ext
    encoded = base64.b64encode(file_path.read_bytes()).decode()
    return f"data:image/{mime};base64,{encoded}"


def cari_gambar(candidates: list[str]):
    for fname in candidates:
        src = get_base64_image(BASE_DIR / fname)
        if src:
            return src
    return None


def ambil_status_gabungan(sisa_hari: int) -> str:
    if sisa_hari > 1000:
        return "Bismillah, masih ada waktu buat upgrade diri, karir, & iman—sambil tetap sayang-sayangan."
    if sisa_hari > 365:
        return "Bismillah, radar keluarga besar mulai aktif—saatnya makin solid dan saling jaga hati."
    if sisa_hari > 90:
        return "Bismillah, udah makin dekat! Kurangi overthinking, perbanyak doa dan ceklis persiapan."
    return "Bismillah, hitungan hari udah tipis banget—jaga kesehatan, senyum terbaik, dan hati yang tenang!"


if "celotehan_aktif" not in st.session_state:
    st.session_state.celotehan_aktif = CELOTEHAN_ACAK[0]

st.markdown(
    """<style>
    @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,600;0,700;1,600&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

    html, body, .stApp {
        font-family: 'Plus Jakarta Sans', sans-serif;
        background: radial-gradient(circle at top, #471932 0%, #1b111e 48%, #0b080f 100%);
        color: #fdf8f6;
    }

    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 2.8rem;
        max-width: 1380px;
    }

    .side-card {
        background: rgba(31, 17, 30, 0.84);
        border: 1px solid rgba(246, 173, 198, 0.24);
        border-radius: 20px;
        padding: 13px 14px;
        margin-bottom: 12px;
        box-shadow: 0 12px 26px rgba(0, 0, 0, 0.36);
        transition: transform 0.2s ease, border-color 0.2s ease;
    }

    .side-card:hover {
        transform: translateY(-2px);
        border-color: rgba(253, 230, 138, 0.45);
    }

    .side-card-pink {
        background: linear-gradient(155deg, rgba(64, 24, 48, 0.86), rgba(28, 15, 27, 0.9));
        border: 1px solid rgba(249, 168, 212, 0.34);
        border-radius: 20px;
        padding: 13px 14px;
        margin-bottom: 12px;
        box-shadow: 0 12px 26px rgba(0, 0, 0, 0.38);
    }

    .side-title {
        font-size: 0.73rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 1px;
        color: #f9a8d4;
        margin-bottom: 7px;
    }

    .side-text {
        font-size: 0.84rem;
        line-height: 1.48;
        color: #f3e2ea;
        margin: 0;
    }

    .side-list {
        font-size: 0.82rem;
        line-height: 1.55;
        color: #f7e8ef;
        margin: 0;
        padding-left: 16px;
    }

    .side-quote {
        font-family: 'Cormorant Garamond', serif;
        font-style: italic;
        font-size: 1.04rem;
        line-height: 1.38;
        color: #fde68a;
        margin: 0;
    }

    .status-pill-row {
        display: flex;
        flex-wrap: wrap;
        gap: 6px;
        margin-top: 8px;
    }

    .mini-chip {
        font-size: 0.7rem;
        font-weight: 600;
        padding: 3px 8px;
        border-radius: 999px;
        background: rgba(253, 230, 138, 0.12);
        border: 1px solid rgba(253, 230, 138, 0.32);
        color: #fef3c7;
    }

    .hero-box {
        background: rgba(30, 17, 29, 0.84);
        border: 1px solid rgba(246, 173, 198, 0.28);
        border-radius: 24px;
        padding: 1.5rem 1.35rem 1.35rem;
        text-align: center;
        box-shadow: 0 22px 48px rgba(0, 0, 0, 0.5);
        margin-bottom: 1.2rem;
    }

    .badge-pill {
        display: inline-block;
        padding: 0.28rem 0.9rem;
        border-radius: 999px;
        font-size: 0.72rem;
        font-weight: 700;
        letter-spacing: 0.9px;
        text-transform: uppercase;
        color: #fbcfe8;
        background: rgba(244, 114, 182, 0.16);
        border: 1px solid rgba(249, 168, 212, 0.35);
        margin-bottom: 0.65rem;
    }

    .main-title {
        font-family: 'Cormorant Garamond', serif;
        font-size: 2.3rem;
        font-weight: 700;
        line-height: 1.15;
        margin: 0 0 0.45rem 0;
        background: linear-gradient(90deg, #fff5f7 0%, #f9a8d4 52%, #fde68a 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }

    .sub-caption {
        color: #e9d5de;
        font-size: 0.88rem;
        margin: 0;
        line-height: 1.5;
    }

    .countdown-section {
        margin-bottom: 1.45rem;
    }

    .timer-grid {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 10px;
        margin-bottom: 1rem;
    }

    .time-card {
        background: linear-gradient(165deg, rgba(45, 25, 43, 0.94), rgba(20, 12, 20, 0.97));
        border-radius: 16px;
        padding: 15px 8px;
        text-align: center;
        box-shadow: 0 12px 24px rgba(0, 0, 0, 0.42);
        border: 1px solid rgba(246, 173, 198, 0.2);
    }

    .time-number {
        font-size: 1.85rem;
        font-weight: 700;
        font-variant-numeric: tabular-nums;
        line-height: 1.1;
        color: #f9a8d4;
    }

    .time-label {
        margin-top: 6px;
        font-size: 0.68rem;
        text-transform: uppercase;
        letter-spacing: 1.4px;
        color: #e2cbd4;
        font-weight: 600;
    }

    .romance-note {
        background: rgba(244, 114, 182, 0.11);
        border: 1px solid rgba(249, 168, 212, 0.28);
        border-radius: 16px;
        padding: 12px 16px;
        text-align: center;
        font-family: 'Cormorant Garamond', serif;
        font-style: italic;
        font-size: 1.1rem;
        color: #fdf2f8;
        margin-bottom: 1rem;
        line-height: 1.42;
    }

    .progress-wrap {
        background: rgba(24, 15, 24, 0.85);
        border: 1px solid rgba(246, 173, 198, 0.18);
        border-radius: 18px;
        padding: 13px 16px;
    }

    .progress-meta {
        display: flex;
        justify-content: space-between;
        font-size: 0.8rem;
        color: #dec7d0;
        margin-bottom: 7px;
    }

    .progress-track {
        width: 100%;
        height: 9px;
        background: rgba(82, 54, 77, 0.75);
        border-radius: 999px;
        overflow: hidden;
    }

    .progress-fill {
        height: 100%;
        border-radius: 999px;
        background: linear-gradient(90deg, #f472b6, #fde68a);
    }

    .gallery-grid {
        display: grid;
        grid-template-columns: repeat(2, 1fr);
        gap: 14px;
        margin-top: 0.3rem;
        margin-bottom: 1.4rem;
    }

    .gallery-card {
        background: rgba(36, 21, 35, 0.86);
        border-radius: 18px;
        padding: 8px;
        border: 1px solid rgba(246, 173, 198, 0.2);
        box-shadow: 0 14px 26px rgba(0, 0, 0, 0.4);
        transition: transform 0.25s ease, border-color 0.25s ease;
    }

    .gallery-card:hover {
        transform: translateY(-3px);
        border-color: rgba(249, 168, 212, 0.55);
    }

    .gallery-img {
        width: 100%;
        height: 170px;
        object-fit: cover;
        border-radius: 13px;
        display: block;
    }

    .photo-caption {
        font-family: 'Cormorant Garamond', serif;
        font-style: italic;
        font-size: 1.02rem;
        color: #fce7f3;
        text-align: center;
        padding: 8px 6px 3px;
        line-height: 1.35;
    }

    .baper-box {
        background: rgba(253, 230, 138, 0.09);
        border: 1px dashed rgba(253, 230, 138, 0.4);
        border-radius: 16px;
        padding: 12px 14px;
        text-align: center;
        font-size: 0.84rem;
        color: #fef3c7;
        margin-bottom: 0.85rem;
        line-height: 1.45;
    }

    .bottom-journey-box {
        background: rgba(26, 15, 26, 0.86);
        border: 1px solid rgba(246, 173, 198, 0.25);
        border-radius: 24px;
        padding: 18px 18px 16px;
        margin-top: 1.8rem;
        box-shadow: 0 18px 40px rgba(0, 0, 0, 0.45);
    }

    .bottom-journey-head {
        display: flex;
        justify-content: space-between;
        align-items: baseline;
        flex-wrap: wrap;
        gap: 8px;
        margin-bottom: 12px;
    }

    .bottom-journey-title {
        font-family: 'Cormorant Garamond', serif;
        font-size: 1.65rem;
        font-weight: 700;
        color: #fbcfe8;
        margin: 0;
    }

    .bottom-journey-sub {
        font-size: 0.82rem;
        color: #dec7d0;
        margin: 0;
    }

    .horizontal-scroll {
        display: flex;
        gap: 14px;
        overflow-x: auto;
        padding-bottom: 10px;
        scroll-behavior: smooth;
    }

    .journey-item {
        flex: 0 0 235px;
        background: rgba(38, 22, 37, 0.92);
        border: 1px solid rgba(246, 173, 198, 0.22);
        border-radius: 18px;
        padding: 8px;
        box-shadow: 0 12px 22px rgba(0, 0, 0, 0.36);
        transition: transform 0.22s ease, border-color 0.22s ease;
    }

    .journey-item:hover {
        transform: translateY(-3px);
        border-color: rgba(253, 230, 138, 0.55);
    }

    .journey-thumb {
        width: 100%;
        height: 150px;
        object-fit: cover;
        border-radius: 12px;
        display: block;
    }

    .journey-chapter {
        font-size: 0.7rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.8px;
        color: #fde68a;
        margin-top: 8px;
        padding: 0 4px;
    }

    .journey-desc {
        font-family: 'Cormorant Garamond', serif;
        font-style: italic;
        font-size: 1.0rem;
        color: #fce7f3;
        padding: 3px 4px 4px;
        line-height: 1.35;
    }

    div.stButton > button {
        width: 100%;
        border-radius: 14px;
        border: 1px solid rgba(249, 168, 212, 0.35);
        background: rgba(244, 114, 182, 0.14);
        color: #fdf2f8;
        font-weight: 600;
        padding: 0.5rem 0.9rem;
        transition: all 0.2s ease;
    }

    div.stButton > button:hover {
        background: rgba(244, 114, 182, 0.26);
        border-color: rgba(253, 230, 138, 0.6);
        color: #ffffff;
    }

    @media (max-width: 640px) {
        .gallery-grid {
            grid-template-columns: 1fr;
        }
        .gallery-img {
            height: 195px;
        }
        .timer-grid {
            grid-template-columns: repeat(2, 1fr);
        }
        .time-number {
            font-size: 1.7rem;
        }
        .main-title {
            font-size: 1.9rem;
        }
        .journey-item {
            flex: 0 0 205px;
        }
    }
</style>""",
    unsafe_allow_html=True,
)

col_kiri, col_tengah, col_kanan = st.columns([1.08, 2.25, 1.08], gap="medium")

with col_kiri:
    st.markdown(
        """<div class="side-card"><div class="side-title">💸 Mode Nabung</div><p class="side-text">Jajan kopi & mie pedas boleh, asal celengan masa depan tetap terisi. Bismillah nggak boncos pas hari H!</p><div class="status-pill-row"><span class="mini-chip">☕ Kopi Aman</span><span class="mini-chip">🏦 Celengan Jalan</span></div></div>""",
        unsafe_allow_html=True,
    )
    st.markdown(
        """<div class="side-card"><div class="side-title">🎤 Pertanyaan Klasik</div><p class="side-quote">“Kapan nyusul?”<br>— Jawaban: Udah dijadwalin, tunggu aja tanggal mainnya 😉</p></div>""",
        unsafe_allow_html=True,
    )
    st.markdown(
        """<div class="side-card-pink"><div class="side-title">📚 Kamus Bucin & Logis</div><ul class="side-list"><li><strong>Rindu:</strong> Ngecek foto lama pas lagi lelah.</li><li><strong>Serius:</strong> Nggak cuma ajak jalan, tapi nyusun masa depan.</li><li><strong>Bismillah:</strong> Kunci utama biar semuanya berkah.</li></ul></div>""",
        unsafe_allow_html=True,
    )
    st.markdown(
        """<div class="side-card"><div class="side-title">🍜 Drama Tanggal Tua</div><p class="side-text">Dompet boleh tipis, tapi perhatian dan doa nggak boleh ikutan menipis. Untung kamu sabar banget 😭🤍</p></div>""",
        unsafe_allow_html=True,
    )

with col_tengah:
    st.markdown(
        """<div class="hero-box"><div class="badge-pill">💍 Bismillah • Menuju Satu Pelaminan</div><div class="main-title">Countdown Hari Nikah • 24 Sept 2030</div><div class="sub-caption">Bismillahirrahmanirrahim • Semoga cinta kita makin dewasa, tabungan makin siap, dan jalannya dimudahkan sampai sah.</div></div>""",
        unsafe_allow_html=True,
    )


    @st.fragment(run_every=1)
    def tampilkan_countdown():
        sekarang = datetime.now(WIB)
        sisa = TARGET_DATE - sekarang

        if sisa.total_seconds() <= 0:
            st.balloons()
            st.markdown(
                '<div class="main-title" style="text-align:center;">💍 ALHAMDULILLAH SAH! WAKTUNYA BAHAGIA SELAMANYA 💍</div>',
                unsafe_allow_html=True,
            )
            return

        hari = sisa.days
        jam, sisa_detik = divmod(sisa.seconds, 3600)
        menit, detik = divmod(sisa_detik, 60)

        total_rentang = (TARGET_DATE - START_DATE).total_seconds()
        sudah_jalan = (sekarang - START_DATE).total_seconds()
        persen = max(0.0, min(100.0, (sudah_jalan / total_rentang) * 100))
        pesan_utama = ambil_status_gabungan(hari)

        st.markdown(
            f"""<div class="countdown-section"><div class="timer-grid"><div class="time-card"><div class="time-number">{hari:,}</div><div class="time-label">Hari Lagi</div></div><div class="time-card"><div class="time-number">{jam:02d}</div><div class="time-label">Jam</div></div><div class="time-card"><div class="time-number">{menit:02d}</div><div class="time-label">Menit</div></div><div class="time-card"><div class="time-number">{detik:02d}</div><div class="time-label">Detik</div></div></div><div class="romance-note">“{pesan_utama}”</div><div class="progress-wrap"><div class="progress-meta"><span>Perjalanan Menuju 24 September 2030 (Bismillah)</span><span><strong>{persen:.2f}%</strong></span></div><div class="progress-track"><div class="progress-fill" style="width: {persen:.2f}%;"></div></div></div></div>""",
            unsafe_allow_html=True,
        )


    tampilkan_countdown()

    cards_html = []
    for key, candidates, cap in FOTO_UTAMA:
        found_src = cari_gambar(candidates)
        if found_src:
            cards_html.append(
                f'<div class="gallery-card"><img src="{found_src}" class="gallery-img" alt="{key}"><div class="photo-caption">{cap}</div></div>'
            )

    if cards_html:
        st.markdown(
            '<div class="gallery-grid">' + "".join(cards_html) + "</div>",
            unsafe_allow_html=True,
        )
    else:
        st.warning(
            "Foto utama belum kebaca nih. Pastiin Foto1.jpeg s.d. Foto4.jpeg ada di folder yang sama dengan app.py."
        )

with col_kanan:
    st.markdown(
        f'<div class="baper-box">💌 <strong>Bisikan Hari Ini:</strong><br>{st.session_state.celotehan_aktif}</div>',
        unsafe_allow_html=True,
    )
    if st.button("🎲 Ganti Celotehan"):
        opsi_lain = [c for c in CELOTEHAN_ACAK if c != st.session_state.celotehan_aktif]
        st.session_state.celotehan_aktif = random.choice(opsi_lain)
        st.rerun()
    st.markdown(
        """<div class="side-card" style="margin-top:10px;"><div class="side-title">🤍 Doa Kecil</div><p class="side-text">Semoga hati selalu saling menjaga, sabar saling menguatkan, dan restu selalu menyertai.</p></div>""",
        unsafe_allow_html=True,
    )
    st.markdown(
        """<div class="side-card-pink"><div class="side-title">🎯 Misi Menuju 2030</div><ul class="side-list"><li>Karir & rezeki makin mapan</li><li>Mental makin siap & dewasa</li><li>Ngopi & jalan bareng terus jalan</li></ul></div>""",
        unsafe_allow_html=True,
    )
    st.markdown(
        """<div class="side-card"><div class="side-title">✨ Catatan Manis</div><p class="side-quote">“Pelan-pelan nggak apa-apa, yang penting arahnya sama dan nggak saling lepas.” — Bismillah</p></div>""",
        unsafe_allow_html=True,
    )

# BAGIAN BAWAH: SCROLL FOTO PROSES DARI AWAL SAMPAI SEKARANG (Chapter 01 s.d. Chapter 12)
proses_items_html = []
for key, candidates, chapter_label, desc_text in FOTO_PROSES_CHAPTERS:
    src_proses = cari_gambar(candidates)
    if src_proses:
        proses_items_html.append(
            f'<div class="journey-item"><img src="{src_proses}" class="journey-thumb" alt="{key}"><div class="journey-chapter">{chapter_label}</div><div class="journey-desc">{desc_text}</div></div>'
        )

if proses_items_html:
    st.markdown(
        '<div class="bottom-journey-box"><div class="bottom-journey-head"><h3 class="bottom-journey-title">📸 Proses dari Awal Sampai Sekarang</h3><p class="bottom-journey-sub">Geser ke samping buat lihat Chapter 01 s.d. Chapter 12 →</p></div><div class="horizontal-scroll">'
        + "".join(proses_items_html)
        + "</div></div>",
        unsafe_allow_html=True,
    )
else:
    st.markdown(
        """<div class="bottom-journey-box"><div class="bottom-journey-head"><h3 class="bottom-journey-title">📸 Proses dari Awal Sampai Sekarang</h3><p class="bottom-journey-sub">Slot Chapter 01 s.d. Chapter 12 siap diisi</p></div><p class="side-text">Belum ada file foto proses yang terdeteksi di folder proyek. Taruh file fotonya dan tekan <strong>R</strong> buat menampilkannya.</p></div>""",
        unsafe_allow_html=True,
    )