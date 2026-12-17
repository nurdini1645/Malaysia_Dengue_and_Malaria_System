import streamlit as st
import pandas as pd
import urllib.parse
import os

# Page configuration
st.set_page_config(
    page_title="Dengue & Malaria Health Checker | Pemeriksa Kesihatan Denggi & Malaria",
    page_icon="🏥",
    layout="centered",
)

# ==================== SESSION STATE INIT ====================
defaults = {
    "step": 1,
    "lang": "EN",
    "theme": "light",
    "show_rash_img": False,
    "show_info_hub": True,
    # Step 1
    "age": 25,
    "gender": None,
    "state": None,
    "city": None,
    "district": None,
    "area_type": None,
    "ever_dengue": None,
    "ever_malaria": None,
    "household_exp": None,
    "stagnant_water": None,
    "forest_travel": None,
    # Step 2
    "fever_bool": False,
    "fever_days": 1,
    "max_temperature_c": 37.0,
    "cyclic_fever": None,
    "headache_bool": False,
    "headache_severity": 0,
    "retro_orbital_pain": 0,
    "muscle_pain_bool": False,
    "muscle_pain": 0,
    "joint_pain": 0,
    # Step 3
    "early_nausea": None,
    "vomiting_bool": False,
    "vomiting_per_day": 1,
    "early_fatigue": None,
    "early_appetite": None,
    "early_sweating": None,
    "early_abdominal": None,
    "early_bleeding": None,
    "early_rash": None,
    "rash_noticed": None,
    "early_chills": None,
    "early_diarrhea": None,
    "malaria_severe_signs": None,
    "include_labs": False,
    "platelet_count": 0,
    "wbc_count": 0,
    "haematocrit_hct_idx": 0,
    "malaria_rdt_idx": 0,
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

lang = st.session_state.lang
is_dark = st.session_state.theme == "dark"

# ==================== DYNAMIC THEME CSS (CLEAN HEALTH HUB STYLE) ====================
if is_dark:
    bg_color = "#0b1120"
    card_bg = "#1e293b"
    text_color = "#f8fafc"
    muted_text = "#cbd5e1"
    border_color = "#334155"
    info_bg = "#172554"
    warn_bg = "#431407"
    help_bg = "#1e293b"
    btn_bg = "#1d4ed8"
    btn_hover = "#1e40af"
    header_grad = "linear-gradient(135deg, #0f766e 0%, #1d4ed8 100%)"
    pill_bg = "#1e293b"
else:
    bg_color = "#f0f6fc"
    card_bg = "#ffffff"
    text_color = "#0f172a"
    muted_text = "#475569"
    border_color = "#dbeafe"
    info_bg = "#eff6ff"
    warn_bg = "#fff7ed"
    help_bg = "#ffffff"
    btn_bg = "#1d4ed8"
    btn_hover = "#1e40af"
    header_grad = "linear-gradient(135deg, #0284c7 0%, #0d9488 100%)"
    pill_bg = "#ffffff"

st.markdown(
    f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

html, body, .stApp, [class*="css"] {{
    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif !important;
}}
.stApp {{
    background-color: {bg_color};
    color: {text_color};
}}
.stApp p, .stApp label, .stApp span {{
    color: {text_color};
}}
/* Header Banner */
.hospital-header {{
    background: {header_grad};
    padding: 26px 28px;
    border-radius: 20px;
    margin-bottom: 14px;
    box-shadow: 0 10px 25px -5px rgba(2, 132, 199, 0.25);
}}
.hospital-header h1, .hospital-header h1 span {{
    color: #ffffff !important;
    margin: 0 !important;
    font-size: 27px !important;
    font-weight: 800 !important;
    letter-spacing: -0.02em;
}}
.hospital-header p {{
    color: rgba(255, 255, 255, 0.94) !important;
    margin: 8px 0 0 0 !important;
    font-size: 15px !important;
    font-weight: 400 !important;
}}
/* Encouraging Banner */
.praise-banner {{
    background: linear-gradient(90deg, #ecfdf5 0%, #eff6ff 100%);
    border: 1px solid #a7f3d0;
    border-left: 6px solid #059669;
    padding: 13px 18px;
    border-radius: 14px;
    margin: 0 0 16px 0;
    font-size: 14px;
    font-weight: 600;
    color: #064e3b !important;
}}
/* Pill Nav / Hub Title */
.hub-pill {{
    background-color: {pill_bg};
    border: 1px solid {border_color};
    border-radius: 999px;
    padding: 10px 20px;
    margin-bottom: 14px;
    box-shadow: 0 4px 12px rgba(15, 23, 42, 0.04);
    text-align: center;
    font-size: 13.5px;
    font-weight: 700;
    color: #1d4ed8 !important;
}}
/* Cards */
.step-card {{
    background-color: {card_bg};
    padding: 18px 22px;
    border-radius: 16px;
    margin-bottom: 16px;
    border: 1px solid {border_color};
    border-left: 6px solid #1d4ed8;
    box-shadow: 0 2px 10px rgba(15, 23, 42, 0.04);
}}
.step-card h3 {{
    color: {text_color} !important;
    margin: 0 0 4px 0 !important;
    font-size: 20px !important;
    font-weight: 700 !important;
}}
.step-card p {{
    color: {muted_text} !important;
    margin: 0 !important;
    font-size: 14px !important;
}}
.notice-box {{
    background-color: {info_bg};
    border: 1px solid rgba(2, 132, 199, 0.2);
    border-left: 5px solid #0284c7;
    padding: 12px 16px;
    border-radius: 12px;
    margin: 10px 0 16px 0;
    font-size: 13.5px;
    color: {text_color} !important;
}}
.warn-explain {{
    background-color: {warn_bg};
    border: 1px solid rgba(234, 88, 12, 0.2);
    border-left: 5px solid #ea580c;
    padding: 10px 14px;
    border-radius: 10px;
    margin: 6px 0 14px 0;
    font-size: 13px;
    color: {text_color} !important;
}}
.metric-card {{
    background-color: {card_bg};
    border: 1px solid {border_color};
    border-radius: 16px;
    padding: 16px;
    text-align: center;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
    margin-bottom: 12px;
}}
.metric-title {{
    font-size: 12.5px;
    font-weight: 600;
    color: {muted_text} !important;
    margin-bottom: 6px;
}}
.metric-val {{
    font-size: 15.5px;
    font-weight: 700;
    color: {text_color} !important;
}}
.clinic-card {{
    background-color: {card_bg};
    border: 1px solid {border_color};
    border-left: 5px solid #0d9488;
    border-radius: 14px;
    padding: 14px 18px;
    margin-bottom: 10px;
    box-shadow: 0 2px 6px rgba(15, 23, 42, 0.04);
}}
.triage-red {{
    background-color: #fef2f2;
    border: 1px solid #fecaca;
    border-left: 7px solid #dc2626;
    padding: 18px;
    border-radius: 16px;
    margin-bottom: 12px;
    height: 100%;
}}
.triage-red h3, .triage-red p {{ color: #7f1d1d !important; }}
.triage-orange {{
    background-color: #fff7ed;
    border: 1px solid #fed7aa;
    border-left: 7px solid #ea580c;
    padding: 18px;
    border-radius: 16px;
    margin-bottom: 12px;
    height: 100%;
}}
.triage-orange h3, .triage-orange p {{ color: #7c2d12 !important; }}
.triage-yellow {{
    background-color: #fefce8;
    border: 1px solid #fef08a;
    border-left: 7px solid #ca8a04;
    padding: 18px;
    border-radius: 16px;
    margin-bottom: 12px;
    height: 100%;
}}
.triage-yellow h3, .triage-yellow p {{ color: #713f12 !important; }}
.triage-green {{
    background-color: #ecfdf5;
    border: 1px solid #a7f3d0;
    border-left: 7px solid #059669;
    padding: 18px;
    border-radius: 16px;
    margin-bottom: 12px;
    height: 100%;
}}
.triage-green h3, .triage-green p {{ color: #064e3b !important; }}
.help-box {{
    background-color: {help_bg};
    border: 2px solid #dc2626;
    border-radius: 16px;
    padding: 18px 22px;
    margin-top: 16px;
    margin-bottom: 16px;
}}
.help-box h4 {{
    color: #dc2626 !important;
    margin: 0 0 10px 0 !important;
    font-weight: 700 !important;
}}
.help-box ul {{
    margin: 0;
    padding-left: 20px;
}}
.help-box li {{
    color: {text_color} !important;
    margin-bottom: 6px;
    font-size: 14.5px;
}}
.stButton > button {{
    background-color: {btn_bg} !important;
    color: #ffffff !important;
    font-size: 14.5px !important;
    font-weight: 600 !important;
    border-radius: 999px !important;
    min-height: 44px !important;
    width: 100% !important;
    border: none !important;
    box-shadow: 0 4px 10px rgba(29, 78, 216, 0.22) !important;
    transition: all 0.2s ease !important;
}}
.stButton > button p, .stButton > button span, .stButton > button div {{
    color: #ffffff !important;
}}
.stButton > button:hover {{
    background-color: {btn_hover} !important;
    transform: translateY(-1px);
}}
.flag-badge {{
    display: inline-flex;
    align-items: center;
    gap: 8px;
    font-weight: 600;
    font-size: 14px;
    padding: 6px 14px;
    border-radius: 999px;
    background-color: {card_bg};
    border: 1px solid {border_color};
}}
.flag-badge img {{
    width: 24px;
    height: 16px;
    border-radius: 2px;
    object-fit: cover;
    box-shadow: 0 1px 2px rgba(0,0,0,0.2);
}}
</style>
""",
    unsafe_allow_html=True,
)

MY_FLAG = "https://flagcdn.com/w40/my.png"
GB_FLAG = "https://flagcdn.com/w40/gb.png"

# ==================== SMART IMAGE FINDER (.jpg / .jpeg / .png) ====================
def find_image(filename: str):
    base_name, ext = os.path.splitext(filename)
    exts = [ext, ".jpg", ".jpeg", ".png", ".JPG", ".JPEG", ".PNG"]
    script_dir = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.getcwd()
    dirs = [os.getcwd(), script_dir, os.path.join(script_dir, "images")]
    for d in dirs:
        for e in exts:
            candidate = os.path.join(d, base_name + e)
            if os.path.isfile(candidate):
                return candidate
    return None

# ==================== COMPREHENSIVE MALAYSIA LOCATIONS ====================
MALAYSIA_LOCATIONS = {
    "W.P. Kuala Lumpur": {
        "Kuala Lumpur": [
            "Bandar Tun Razak", "Bangsar", "Batu", "Brickfields", "Bukit Bintang",
            "Bukit Jalil", "Cheras", "Kepong", "Lembah Pantai", "Segambut",
            "Seputeh", "Sentul", "Setapak", "Setiawangsa", "Titiwangsa", "Wangsa Maju",
        ],
    },
    "Selangor": {
        "Shah Alam": ["Seksyen 1–13", "Seksyen 14–24", "Seksyen 25–36", "Bukit Jelutong", "Kota Kemuning", "Setia Alam", "Subang Bestari"],
        "Petaling Jaya": ["Ara Damansara", "Bandar Utama", "Damansara Utama", "Kelana Jaya", "Kota Damansara", "SS2", "Sungai Way", "Sunway"],
        "Subang Jaya": ["Bandar Sunway", "Putra Heights", "SS12–SS19", "USJ 1–15", "USJ 16–27", "Puchong Jaya", "Bandar Puteri Puchong"],
        "Klang": ["Bandar Klang", "Bandar Bukit Tinggi", "Bandar Botanic", "Kapar", "Meru", "Pandamaran", "Pelabuhan Klang", "Rantau Panjang"],
        "Kajang": ["Bandar Kajang", "Bandar Baru Bangi", "Bangi", "Cheras Selatan", "Balakong", "Semenyih", "Sungai Long", "Beranang"],
        "Gombak": ["Batu Caves", "Gombak Setia", "Kuang", "Rawang", "Selayang", "Taman Melawati", "Ulu Klang"],
        "Ampang Jaya": ["Ampang", "Bandar Baru Ampang", "Pandan Indah", "Pandan Jaya", "Taman Kosas", "Ulu Kelang"],
        "Sepang": ["Cyberjaya", "Dengkil", "Salak Tinggi", "Sungai Pelek", "KLIA Area"],
        "Kuala Selangor": ["Bestari Jaya", "Ijok", "Kuala Selangor", "Puncak Alam", "Saujana Utama", "Tanjong Karang"],
        "Hulu Selangor": ["Batang Kali", "Bukit Beruntung", "Kuala Kubu Bharu", "Serendah", "Ulu Yam"],
        "Kuala Langat": ["Banting", "Jenjarom", "Telok Panglima Garang", "Sijangkang", "Morib", "Tanjong Sepat"],
        "Sabak Bernam": ["Sabak", "Sekinchan", "Sungai Besar"],
    },
    "W.P. Putrajaya": {
        "Putrajaya": ["Presint 1–4", "Presint 5–8", "Presint 9–11", "Presint 12–15", "Presint 16–18", "Presint 19–20"],
    },
    "W.P. Labuan": {
        "Labuan": ["Bandar Labuan", "Rancha-Rancha", "Sungai Bedaun", "Layang-Layangan", "Kiamsam"],
    },
    "Johor": {
        "Johor Bahru": ["Bandaraya JB", "Bukit Indah", "Gelang Patah", "Larkin", "Permas Jaya", "Skudai", "Tampoi", "Tebrau", "Ulu Tiram"],
        "Pasir Gudang": ["Bandar Pasir Gudang", "Masai", "Kota Masai", "Taman Scientex", "Kong Kong"],
        "Kulai": ["Bandar Kulai", "Senai", "Indahpura", "Kelapa Sawit"],
        "Batu Pahat": ["Bandar Penggaram", "Ayer Hitam", "Parit Raja", "Sri Gading", "Yong Peng", "Rengit"],
        "Muar": ["Bandar Maharani", "Bakri", "Bukit Pasir", "Pagoh", "Parit Jawa"],
        "Kluang": ["Bandar Kluang", "Paloh", "Renggam", "Simpang Renggam"],
        "Pontian": ["Bandar Pontian", "Pekan Nanas", "Benut", "Kukup"],
        "Kota Tinggi": ["Bandar Kota Tinggi", "Desaru", "Pengerang", "Bandar Penawar"],
        "Segamat": ["Bandar Segamat", "Labis", "Buloh Kasap", "Jementah"],
        "Tangkak": ["Bandar Tangkak", "Bukit Gambir", "Sagil", "Ledang"],
        "Mersing": ["Bandar Mersing", "Endau", "Jemaluang"],
    },
    "Pulau Pinang": {
        "George Town": ["Air Itam", "Batu Ferringhi", "Gelugor", "Jelutong", "Pulau Tikus", "Tanjung Bungah", "Tanjung Tokong"],
        "Bayan Lepas": ["Bayan Baru", "Balik Pulau", "Relau", "Sungai Ara", "Teluk Kumbar"],
        "Seberang Perai Utara": ["Kepala Batas", "Butterworth", "Tasek Gelugor", "Permatang Pauh"],
        "Seberang Perai Tengah": ["Bukit Mertajam", "Perai", "Seberang Jaya", "Alma", "Simpang Ampat"],
        "Seberang Perai Selatan": ["Nibong Tebal", "Batu Kawan", "Jawi", "Sungai Bakap"],
    },
    "Perak": {
        "Ipoh": ["Bandaraya Ipoh", "Bercham", "Gunung Rapat", "Klebang", "Menglembu", "Meru Raya", "Tambun", "Tasek"],
        "Taiping": ["Bandar Taiping", "Kamunting", "Simpang", "Changkat Jering", "Batu Kurau"],
        "Manjung": ["Sitiawan", "Seri Manjung", "Lumut", "Ayer Tawar", "Pantai Remis"],
        "Batu Gajah": ["Bandar Batu Gajah", "Gopeng", "Pusing", "Tanjung Tualang"],
        "Teluk Intan": ["Bandar Teluk Intan", "Langkap", "Hutan Melintang"],
        "Kampar": ["Bandar Kampar", "Malim Nawar", "Kuala Dipang"],
        "Kuala Kangsar": ["Bandar Kuala Kangsar", "Sungai Siput", "Padang Rengas"],
        "Tanjung Malim": ["Bandar Tanjung Malim", "Slim River", "Behrang"],
        "Seri Iskandar": ["Bota", "Tronoh", "Parit", "Bandar Universiti"],
    },
    "Negeri Sembilan": {
        "Seremban": ["Bandar Seremban", "Seremban 2", "Senawang", "Ampangan", "Rasah", "Sikamat", "Mantin", "Rantau"],
        "Nilai": ["Bandar Baru Nilai", "Bandar Enstek", "Labu", "Pajam"],
        "Port Dickson": ["Bandar Port Dickson", "Lukut", "Teluk Kemang", "Linggi"],
        "Jempol": ["Bahau", "Bandar Seri Jempol", "Batu Kikir"],
        "Tampin": ["Bandar Tampin", "Gemas", "Gemencheh"],
        "Kuala Pilah": ["Bandar Kuala Pilah", "Jelebu", "Rembau"],
    },
    "Melaka": {
        "Melaka Tengah": ["Bandaraya Melaka", "Ayer Keroh", "Batu Berendam", "Bukit Baru", "Cheng", "Klebang", "Telok Mas"],
        "Alor Gajah": ["Bandar Alor Gajah", "Durian Tunggal", "Masjid Tanah", "Sungai Udang", "Pulau Sebang"],
        "Jasin": ["Bandar Jasin", "Merlimau", "Bemban", "Sungai Rambai"],
    },
    "Kedah": {
        "Alor Setar": ["Bandar Alor Setar", "Anak Bukit", "Kuala Kedah", "Mergong", "Pokok Sena"],
        "Sungai Petani": ["Bandar Sungai Petani", "Bandar Laguna Merbok", "Bedong", "Gurun", "Merbok", "Tikam Batu"],
        "Kulim": ["Bandar Kulim", "Kulim Hi-Tech", "Lunas", "Padang Serai"],
        "Langkawi": ["Kuah", "Padang Matsirat", "Pantai Cenang", "Ayer Hangat"],
        "Kubang Pasu": ["Jitra", "Changlun", "Bukit Kayu Hitam", "Sintok"],
        "Baling": ["Bandar Baling", "Kuala Ketil", "Sik", "Pendang", "Yan"],
    },
    "Pahang": {
        "Kuantan": ["Bandar Kuantan", "Beserah", "Gambang", "Indera Mahkota", "Jaya Gading", "Kempadang", "Tanjung Lumpur"],
        "Temerloh": ["Bandar Temerloh", "Mentakab", "Kuala Krau", "Lanchang"],
        "Bentong": ["Bandar Bentong", "Genting Highlands", "Karak"],
        "Pekan": ["Bandar Pekan", "Peramu", "Nenasi"],
        "Rompin": ["Bandar Rompin", "Muadzam Shah", "Tioman"],
        "Raub": ["Bandar Raub", "Jerantut", "Kuala Lipis", "Cameron Highlands", "Bera"],
    },
    "Terengganu": {
        "Kuala Terengganu": ["Bandar KT", "Batu Buruk", "Cabang Tiga", "Chendering", "Losong", "Manir"],
        "Kuala Nerus": ["Gong Badak", "Seberang Takir", "Batu Rakit", "Tepoh"],
        "Kemaman": ["Chukai", "Kerteh", "Kemasik", "Paka", "Kijal"],
        "Dungun": ["Bandar Dungun", "Paka", "Bukit Besi", "Kuala Abang"],
        "Besut": ["Jertih", "Kuala Besut", "Kampung Raja"],
        "Marang": ["Bandar Marang", "Wakaf Tapai", "Setiu", "Hulu Terengganu"],
    },
    "Kelantan": {
        "Kota Bharu": ["Bandar Kota Bharu", "Kubang Kerian", "Pengkalan Chepa", "Peringat", "Ketereh", "Kok Lanas"],
        "Pasir Mas": ["Bandar Pasir Mas", "Rantau Panjang", "Tendong"],
        "Tumpat": ["Bandar Tumpat", "Wakaf Bharu", "Pengkalan Kubor"],
        "Bachok": ["Bandar Bachok", "Jelawat", "Tawang"],
        "Tanah Merah": ["Bandar Tanah Merah", "Machang", "Pasir Puteh", "Kuala Krai", "Gua Musang"],
    },
    "Perlis": {
        "Kangar": ["Bandar Kangar", "Sena", "Titi Tinggi", "Beseri"],
        "Arau": ["Bandar Arau", "Pauh", "Jejawi"],
        "Padang Besar": ["Padang Besar", "Kaki Bukit"],
        "Kuala Perlis": ["Kuala Perlis", "Simpang Empat", "Sanglang"],
    },
    "Sabah": {
        "Kota Kinabalu": ["Bandaraya KK", "Inanam", "Kepayan", "Likas", "Luyang", "Menggatal", "Sepanggar", "Tanjung Aru"],
        "Penampang": ["Donggongon", "Bundusan", "Putatan", "Kinarut"],
        "Sandakan": ["Bandar Sandakan", "Batu 4–8", "Batu Sapi", "Libaran"],
        "Tawau": ["Bandar Tawau", "Balung", "Apas", "Kalabakan"],
        "Lahad Datu": ["Bandar Lahad Datu", "Tungku", "Silam"],
        "Keningau": ["Bandar Keningau", "Beaufort", "Papar", "Tuaran", "Ranau", "Semporna", "Kudat"],
    },
    "Sarawak": {
        "Kuching": ["Bandaraya Kuching", "Batu Kawa", "Demak Laut", "Matang", "Petra Jaya", "Tabuan Jaya", "Pending"],
        "Samarahan": ["Kota Samarahan", "Asajaya", "Serian"],
        "Miri": ["Bandar Miri", "Lutong", "Permyjaya", "Pujut", "Senadin"],
        "Sibu": ["Bandar Sibu", "Bawang Assan", "Sibu Jaya", "Selangau"],
        "Bintulu": ["Bandar Bintulu", "Kidurong", "Tatau", "Sebauh"],
        "Sri Aman": ["Bandar Sri Aman", "Betong", "Sarikei", "Mukah", "Kapit", "Limbang", "Lawas"],
    },
}

CLINIC_DIRECTORY = {
    "W.P. Kuala Lumpur": [
        ("Hospital Kuala Lumpur (HKL)", "Jalan Pahang, 50586 Kuala Lumpur", "24h Emergency, Dengue & Malaria"),
        ("Hospital Canselor Tuanku Muhriz (HCTM / HUKM)", "Cheras, 56000 Kuala Lumpur", "24h Emergency & Infectious Disease"),
        ("Klinik Kesihatan Cheras / Setapak / Jinjang", "Nearest KKM Clinic in your area", "Dengue NS1, FBC & Malaria BFMP"),
    ],
    "Selangor": [
        ("Hospital Shah Alam", "Seksyen 7, 40000 Shah Alam", "24h Emergency & Trauma"),
        ("Hospital Sungai Buloh", "Jalan Hospital, 47000 Sungai Buloh", "Infectious Disease Reference Centre"),
        ("Hospital Tengku Ampuan Rahimah (HTAR)", "Jalan Langat, 41200 Klang", "24h Emergency & Trauma"),
        ("Pusat Perubatan Universiti Malaya (PPUM)", "Lembah Pantai / Petaling Jaya", "24h Emergency & Dengue/Malaria Care"),
        ("Hospital Serdang / Hospital Kajang / Hospital Selayang", "Nearest district hospital", "24h Emergency & Trauma"),
    ],
    "W.P. Putrajaya": [
        ("Hospital Putrajaya", "Presint 7, 62250 Putrajaya", "24h Emergency & Trauma"),
        ("Klinik Kesihatan Presint 9 & Presint 18", "Putrajaya", "Dengue NS1, FBC & Malaria BFMP"),
    ],
    "W.P. Labuan": [
        ("Hospital Nukleus Labuan", "Jalan Tanjung Taras, Labuan", "24h Emergency & Trauma"),
        ("Klinik Kesihatan Membedai", "Labuan", "Dengue NS1, FBC & Malaria BFMP"),
    ],
    "Johor": [
        ("Hospital Sultanah Aminah (HSA)", "Johor Bahru", "24h Emergency & Trauma"),
        ("Hospital Sultan Ismail (HSI)", "Tebrau, Johor Bahru", "24h Emergency & Infectious Disease"),
        ("Hospital Sultanah Nora Ismail", "Batu Pahat", "24h Emergency & Trauma"),
        ("Hospital Pakar Sultanah Fatimah", "Muar", "24h Emergency & Trauma"),
    ],
    "Pulau Pinang": [
        ("Hospital Pulau Pinang (HPP)", "Jalan Residensi, George Town", "24h Emergency & Trauma"),
        ("Hospital Seberang Jaya", "Seberang Jaya, Perai", "24h Emergency & Trauma"),
        ("Hospital Bukit Mertajam / Kepala Batas", "Seberang Perai", "24h Emergency & Trauma"),
    ],
    "Perak": [
        ("Hospital Raja Permaisuri Bainun (HRPB)", "Ipoh", "24h Emergency & Trauma"),
        ("Hospital Taiping", "Taiping", "24h Emergency & Trauma"),
        ("Hospital Seri Manjung / Teluk Intan", "Manjung / Hilir Perak", "24h Emergency & Trauma"),
    ],
    "Negeri Sembilan": [
        ("Hospital Tuanku Ja'afar (HTJ)", "Seremban", "24h Emergency & Trauma"),
        ("Hospital Port Dickson", "Port Dickson", "24h Emergency & Trauma"),
    ],
    "Melaka": [
        ("Hospital Melaka", "Jalan Mufti Haji Khalil, Melaka", "24h Emergency & Trauma"),
        ("Hospital Alor Gajah / Hospital Jasin", "Alor Gajah / Jasin", "24h Emergency & Trauma"),
    ],
    "Kedah": [
        ("Hospital Sultanah Bahiyah", "Alor Setar", "24h Emergency & Trauma"),
        ("Hospital Sultan Abdul Halim", "Sungai Petani", "24h Emergency & Trauma"),
        ("Hospital Kulim / Sultanah Maliha (Langkawi)", "Kulim / Langkawi", "24h Emergency & Trauma"),
    ],
    "Pahang": [
        ("Hospital Tengku Ampuan Afzan (HTAA)", "Kuantan", "24h Emergency & Trauma"),
        ("Hospital Sultan Haji Ahmad Shah", "Temerloh", "24h Emergency & Trauma"),
    ],
    "Terengganu": [
        ("Hospital Sultanah Nur Zahirah (HSNZ)", "Kuala Terengganu", "24h Emergency & Trauma"),
        ("Hospital Kemaman / Hospital Dungun", "Kemaman / Dungun", "24h Emergency & Trauma"),
    ],
    "Kelantan": [
        ("Hospital Raja Perempuan Zainab II (HRPZ II)", "Kota Bharu", "24h Emergency & Trauma"),
        ("Hospital Pakar USM (HPUSM)", "Kubang Kerian", "24h Emergency & Infectious Disease"),
    ],
    "Perlis": [
        ("Hospital Tuanku Fauziah (HTF)", "Kangar", "24h Emergency & Trauma"),
    ],
    "Sabah": [
        ("Hospital Queen Elizabeth I & II", "Kota Kinabalu", "24h Emergency & Infectious Disease"),
        ("Hospital Duchess of Kent", "Sandakan", "24h Emergency & Trauma"),
        ("Hospital Tawau / Lahad Datu / Keningau", "Sabah", "24h Emergency & Malaria Referral"),
    ],
    "Sarawak": [
        ("Hospital Umum Sarawak (HUS)", "Kuching", "24h Emergency & Infectious Disease"),
        ("Hospital Miri / Hospital Sibu / Hospital Bintulu", "Sarawak", "24h Emergency & Malaria Referral"),
    ],
}

# ==================== CLEAN BILINGUAL DICTIONARY ====================
TEXT = {
    "EN": {
        "title": "🏥 Dengue & Malaria Health Checker",
        "subtitle": "Quick & friendly self-check to spot dengue and malaria early and know when to see a doctor.",
        "praise": "🌟 Good job taking care of your health! Checking your symptoms early with our system is an important first step in prevention.",
        "hub_title": "📚 HEALTH INFORMATION HUB — Know Dengue & Malaria",
        "hub_toggle_hide": "Hide Health Information Guides",
        "hub_toggle_show": "Show Health Information Guides",
        "step_label": "Step {step} of 4",
        "err_missing": "⚠️ Please complete these fields before continuing: {fields}",
        "switch_lang_btn": "Tukar ke Bahasa Melayu",
        "light_btn": "☀️ Light Mode",
        "dark_btn": "🌙 Dark Mode",
        # Step 1
        "step1_title": "👤 Step 1: About You & Your Area",
        "step1_desc": "Basic info helps us check both dengue & malaria risks and suggest nearby clinics.",
        "age": "Age (years) — Enter 0 for babies under 1 year",
        "gender": "Gender",
        "gender_opts": ["Male", "Female"],
        "state": "State",
        "city": "City / Town",
        "district": "District / Area",
        "select_state_ph": "-- Select State --",
        "select_city_ph": "-- Select City --",
        "select_district_ph": "-- Select District --",
        "area_type": "Type of Neighbourhood",
        "area_opts": [
            "Urban (City / High-rise / Town)",
            "Semi-urban (Suburb / Housing Area)",
            "Rural (Village)",
        ],
        "ever_dengue": "Have you had dengue before?",
        "ever_malaria": "Have you had malaria before?",
        "household_exp": "Anyone at home or next door had dengue in the last 14 days?",
        "stagnant_water": "Any stagnant water near your home (flower pots, drains, containers)?",
        "forest_travel": "Visited or stayed in a forested / rural interior area in the last 30 days?",
        "yes_no": ["No", "Yes"],
        "yes_no_unk": ["No", "Yes", "Not Sure"],
        "next_step2": "Next: Fever & Pain ➡️",
        # Step 2
        "step2_title": "🌡️ Step 2: Fever & Body Aches",
        "step2_desc": "Tick the box only if you have that symptom. Extra questions will appear automatically.",
        "fever_bool": "🌡️ Do you have a fever or feel hot?",
        "fever_days": "How many days have you had a fever?",
        "max_temp": "Highest Body Temperature in °C (Normal: ~37.0°C | Fever: 38.0°C+)",
        "cyclic_fever": "Does the fever come and go in cycles (chills → high fever → sweating)?",
        "headache_bool": "🤕 Do you have a headache?",
        "headache_sev": "How bad is your headache? (0 = No pain, 10 = Worst pain)",
        "retro_pain": "Pain behind your eyes, especially when moving them (0 = None, 10 = Very painful)",
        "muscle_bool": "💪 Do you have muscle aches or body pain?",
        "muscle_sev": "How bad is your muscle pain? (0 = None, 10 = Very painful)",
        "joint_sev": "How bad is your joint / bone pain? (0 = None, 10 = Very painful)",
        "back": "⬅️ Back",
        "next_step3": "Next: Other Symptoms & Labs ➡️",
        # Step 3
        "step3_title": "🔍 Step 3: Other Symptoms & Blood Test",
        "step3_desc": "Please answer every symptom below. Blood test is optional.",
        "stomach_group": "🤢 Stomach, Nausea & Vomiting",
        "nausea": "Feeling sick / wanting to vomit (Nausea)",
        "vomit_bool": "Have you been vomiting?",
        "vomit_day": "How many times did you vomit in the last 24 hours?",
        "general_group": "😫 General Feeling (Dengue & Malaria)",
        "fatigue": "Extreme tiredness or weakness (Fatigue)",
        "appetite": "Loss of appetite (Not wanting to eat or drink)",
        "chills": "Shivering or feeling cold (Chills)",
        "sweating": "Excessive sweating or night sweats (Sweating)",
        "diarrhea": "Loose watery stools (Diarrhea)",
        "warning_group": "🚨 Important Warning Signs",
        "abdominal": "⚠️ Stomach or tummy pain",
        "abdominal_help": "<b>When to tick Yes:</b> Constant or worsening tummy ache, sharp pain (especially upper right side), or pain when your tummy is gently pressed—not just normal mild hunger pangs.",
        "bleeding": "⚠️ Any bleeding",
        "bleeding_help": "<b>When to tick Yes:</b> Bleeding gums when brushing teeth, sudden nosebleed, tiny flat red/purple spots under the skin, easy bruising, vomiting blood, or black/tarry stool.",
        "malaria_severe": "⚠️ Severe Malaria signs (confusion, drowsiness, trouble breathing, yellowing eyes/skin, or dark urine)",
        "rash_group": "🔴 Skin Rash Check",
        "rash": "Skin rash or red patches",
        "rash_noticed": "Doctor or family noticed a dengue-like skin rash",
        "rash_btn_show": "👁️ View example of dengue skin rash",
        "rash_btn_hide": "🙈 Hide rash example picture",
        "rash_caption": "Example reference: Dengue rash often looks like flat red blotches or tiny red dots on the arms, chest, or legs.",
        "lab_header": "🧪 Blood Test Results (Optional)",
        "lab_desc": "Only tick this if you already did a blood test (FBC / BFMP / RDT) at a clinic.",
        "include_labs": "I have my blood test results to enter",
        "platelet": "Platelet Count (/uL) — Normal: 150,000 – 450,000",
        "wbc": "White Blood Cell / WBC (/uL) — Normal: 4,000 – 11,000",
        "hct": "Haematocrit (HCT) Blood Thickness Status",
        "hct_opts": [
            "Normal Baseline (≤40% female, ≤46% male)",
            "Slightly Thick / Moderate Rise (10% – 19% rise)",
            "⚠️ Very Thick Blood / Significant Leakage (≥20% rise)",
        ],
        "malaria_rdt": "Malaria Blood Test (BFMP / RDT Result)",
        "malaria_rdt_opts": ["Not Done / Unknown", "Negative", "⚠️ Positive"],
        "run_eval": "🩺 Check My Health Result",
        # Step 4
        "step4_title": "📋 Your Dengue & Malaria Health Results",
        "warning_header": "⚠️ Warning Signs Found:",
        "prevent_title": "🛡️ Prevention Posters for Moderate Risk",
        "clinic_title": "🏥 Nearest Hospitals & Clinics ({location})",
        "clinic_sub": "Recommended facilities near your selected area. Inform triage: \"Suspected Dengue / Malaria\".",
        "maps_btn": "🗺️ Search Nearby Dengue & Malaria Clinics on Google Maps",
        "help_title": "🚑 Emergency Contacts (Malaysia)",
        "help_body": "<ul><li><b>🚨 Emergency Ambulance (24h):</b> Call <b>999</b> right away for bleeding, severe tummy pain, constant vomiting, confusion, or trouble breathing.</li><li><b>📞 KKM CPRC Hotline:</b> <b>03-8881 0200 / 03-8881 0600</b></li></ul>",
        "summary_header": "📌 Blood Test Snapshot",
        "col_item": "Health Check Item",
        "col_status": "Your Status",
        "rules_expander": "🔬 View All Clinical Rules Matched ({count} of 110 total rules fired)",
        "start_over": "🔄 Check Another Person / Start Over",
        "disclaimer": "⚕️ Medical Note: This tool provides educational guidance only and does not replace a doctor's examination or blood test.",
    },
    "MS": {
        "title": "🏥 Pemeriksa Kesihatan Denggi & Malaria",
        "subtitle": "Semakan mudah & mesra untuk kenal pasti denggi dan malaria awal serta tahu bila perlu ke doktor.",
        "praise": "🌟 Syabas kerana menjaga kesihatan anda! Menyemak gejala awal menggunakan sistem kami adalah langkah pencegahan pertama yang sangat penting.",
        "hub_title": "📚 HAB INFO KESIHATAN — Kenali Denggi & Malaria",
        "hub_toggle_hide": "Sembunyikan Info Kesihatan",
        "hub_toggle_show": "Lihat Info Kesihatan",
        "step_label": "Langkah {step} daripada 4",
        "err_missing": "⚠️ Sila lengkapkan ruangan ini sebelum teruskan: {fields}",
        "switch_lang_btn": "Switch to English",
        "light_btn": "☀️ Mod Cerah",
        "dark_btn": "🌙 Mod Gelap",
        # Step 1
        "step1_title": "👤 Langkah 1: Maklumat Anda & Kawasan",
        "step1_desc": "Maklumat asas membantu menilai risiko denggi & malaria serta cadangkan klinik terdekat.",
        "age": "Umur (tahun) — Masukkan 0 untuk bayi bawah 1 tahun",
        "gender": "Jantina",
        "gender_opts": ["Lelaki", "Perempuan"],
        "state": "Negeri",
        "city": "Bandar",
        "district": "Daerah / Kawasan",
        "select_state_ph": "-- Pilih Negeri --",
        "select_city_ph": "-- Pilih Bandar --",
        "select_district_ph": "-- Pilih Daerah --",
        "area_type": "Jenis Kawasan Kediaman",
        "area_opts": [
            "Bandar (Kondominium / Bandaraya)",
            "Pinggir Bandar (Taman Perumahan)",
            "Luar Bandar (Kampung)",
        ],
        "ever_dengue": "Pernahkah anda menghidap denggi sebelum ini?",
        "ever_malaria": "Pernahkah anda menghidap malaria sebelum ini?",
        "household_exp": "Ada ahli rumah atau jiran kena denggi dalam 14 hari lepas?",
        "stagnant_water": "Ada air bertakung dekat rumah (pasu, longkang, bekas terbiar)?",
        "forest_travel": "Ada melawat atau bermalam di kawasan hutan / pedalaman dalam 30 hari lepas?",
        "yes_no": ["Tidak", "Ya"],
        "yes_no_unk": ["Tidak", "Ya", "Tidak Pasti"],
        "next_step2": "Seterusnya: Demam & Sakit Badan ➡️",
        # Step 2
        "step2_title": "🌡️ Langkah 2: Demam & Sakit Badan",
        "step2_desc": "Tandakan kotak jika anda alami gejala tersebut. Soalan tambahan akan muncul automatik.",
        "fever_bool": "🌡️ Adakah anda demam atau badan terasa panas?",
        "fever_days": "Sudah berapa hari demam?",
        "max_temp": "Suhu Badan Tertinggi dalam °C (Normal: ~37.0°C | Demam: 38.0°C+)",
        "cyclic_fever": "Adakah demam datang secara berkitar (menggigil → panas tinggi → berpeluh)?",
        "headache_bool": "🤕 Adakah anda sakit kepala?",
        "headache_sev": "Tahap sakit kepala (0 = Tiada, 10 = Sangat sakit)",
        "retro_pain": "Sakit belakang biji mata bila menggerakkan mata (0 = Tiada, 10 = Sangat sakit)",
        "muscle_bool": "💪 Adakah anda sakit otot atau lenguh badan?",
        "muscle_sev": "Tahap sakit otot (0 = Tiada, 10 = Sangat sakit)",
        "joint_sev": "Tahap sakit sendi / tulang (0 = Tiada, 10 = Sangat sakit)",
        "back": "⬅️ Kembali",
        "next_step3": "Seterusnya: Gejala Lain & Ujian Darah ➡️",
        # Step 3
        "step3_title": "🔍 Langkah 3: Gejala Lain & Ujian Darah",
        "step3_desc": "Sila jawab semua gejala di bawah. Ujian darah adalah pilihan.",
        "stomach_group": "🤢 Perut, Loya & Muntah",
        "nausea": "Rasa loya atau mual",
        "vomit_bool": "Adakah anda muntah-muntah?",
        "vomit_day": "Berapa kali anda muntah dalam 24 jam lepas?",
        "general_group": "😫 Keadaan Umum (Denggi & Malaria)",
        "fatigue": "Terlalu letih atau tidak bermaya",
        "appetite": "Hilang selera makan atau minum",
        "chills": "Menggigil atau rasa sejuk",
        "sweating": "Berpeluh berlebihan atau peluh malam",
        "diarrhea": "Cirit-birit / najis cair",
        "warning_group": "🚨 Tanda Amaran Penting",
        "abdominal": "⚠️ Sakit perut atau memulas",
        "abdominal_help": "<b>Bila perlu tanda Ya:</b> Sakit perut berterusan atau makin teruk, sakit mencucuk (terutama bahagian kanan atas), atau sakit bila perut ditekan perlahan—bukan sekadar lapar biasa.",
        "bleeding": "⚠️ Sebarang pendarahan",
        "bleeding_help": "<b>Bila perlu tanda Ya:</b> Gusi berdarah masa gosok gigi, hidung berdarah tiba-tiba, bintik merah/ungu halus bawah kulit, mudah lebam, muntah darah, atau najis hitam pekat.",
        "malaria_severe": "⚠️ Tanda Malaria teruk (keliru, mengantuk, sesak nafas, mata/kulit kekuningan, atau air kencing gelap)",
        "rash_group": "🔴 Pemeriksaan Ruam Kulit",
        "rash": "Ruam kulit atau tompok merah",
        "rash_noticed": "Doktor atau keluarga perasan ruam denggi pada kulit",
        "rash_btn_show": "👁️ Lihat contoh gambar ruam denggi",
        "rash_btn_hide": "🙈 Sembunyikan gambar contoh ruam",
        "rash_caption": "Rujukan contoh: Ruam denggi biasanya kelihatan seperti tompok merah rata atau bintik merah halus pada tangan, dada, atau kaki.",
        "lab_header": "🧪 Keputusan Ujian Darah (Pilihan)",
        "lab_desc": "Tandakan jika anda sudah buat ujian darah (FBC / BFMP / RDT) di klinik.",
        "include_labs": "Saya ada keputusan ujian darah untuk dimasukkan",
        "platelet": "Bacaan Platelet (/uL) — Normal: 150,000 – 450,000",
        "wbc": "Sel Darah Putih / WBC (/uL) — Normal: 4,000 – 11,000",
        "hct": "Status Kepekatan Darah / Haematocrit (HCT)",
        "hct_opts": [
            "Paras Normal (≤40% wanita, ≤46% lelaki)",
            "Sedikit Pekat / Peningkatan Sederhana (naik 10% – 19%)",
            "⚠️ Darah Sangat Pekat / Kebocoran Ketara (naik ≥20%)",
        ],
        "malaria_rdt": "Ujian Darah Malaria (BFMP / RDT)",
        "malaria_rdt_opts": ["Belum Buat / Tidak Tahu", "Negatif", "⚠️ Positif"],
        "run_eval": "🩺 Semak Keputusan Kesihatan Saya",
        # Step 4
        "step4_title": "📋 Keputusan Saringan Denggi & Malaria Anda",
        "warning_header": "⚠️ Tanda Amaran Dikesan:",
        "prevent_title": "🛡️ Poster Pencegahan (Risiko Sederhana)",
        "clinic_title": "🏥 Hospital & Klinik Terdekat ({location})",
        "clinic_sub": "Kemudahan disyorkan berhampiran kawasan anda. Maklumkan jururawat saringan: \"Disyaki Denggi / Malaria\".",
        "maps_btn": "🗺️ Cari Klinik Denggi & Malaria Terdekat di Google Maps",
        "help_title": "🚑 Talian Kecemasan (Malaysia)",
        "help_body": "<ul><li><b>🚨 Ambulans Kecemasan (24 Jam):</b> Hubungi <b>999</b> segera jika ada pendarahan, sakit perut teruk, muntah berterusan, keliru, atau sesak nafas.</li><li><b>📞 Talian CPRC KKM:</b> <b>03-8881 0200 / 03-8881 0600</b></li></ul>",
        "summary_header": "📌 Ringkasan Ujian Darah Anda",
        "col_item": "Perkara Diperiksa",
        "col_status": "Status Anda",
        "rules_expander": "🔬 Lihat Semua Peraturan Klinikal Sepadan ({count} daripada 110 peraturan aktif)",
        "start_over": "🔄 Semak Individu Lain / Mula Semula",
        "disclaimer": "⚕️ Nota Perubatan: Alat ini memberi panduan pendidikan sahaja dan tidak menggantikan pemeriksaan doktor atau ujian darah.",
    },
}

t = TEXT[lang]

# ==================== CLASSIFICATION HELPERS ====================
def classify_age_group(age: int, lang: str) -> str:
    if age < 1:
        return "Infant (<12 mo) — High Risk" if lang == "EN" else "Bayi (<12 bln) — Risiko Tinggi"
    elif age <= 12:
        return "Child (1–12 yrs)" if lang == "EN" else "Kanak-kanak (1–12 thn)"
    elif age <= 60:
        return "Teen / Adult (13–60 yrs)" if lang == "EN" else "Remaja / Dewasa (13–60 thn)"
    else:
        return "Senior (>60 yrs) — High Risk" if lang == "EN" else "Warga Emas (>60 thn) — Risiko Tinggi"

def classify_fever_status(max_temp_c: float, has_fever: bool, lang: str) -> str:
    if not has_fever or max_temp_c < 38.0:
        return "No Fever (<38.0°C)" if lang == "EN" else "Tiada Demam (<38.0°C)"
    elif max_temp_c <= 38.9:
        return "Moderate (38.0–38.9°C)" if lang == "EN" else "Sederhana (38.0–38.9°C)"
    else:
        return "High (≥39.0°C)" if lang == "EN" else "Tinggi (≥39.0°C)"

def classify_fever_phase(days: int, has_fever: bool, lang: str) -> str:
    if not has_fever or days == 0:
        return "No Active Fever" if lang == "EN" else "Tiada Demam Aktif"
    elif days <= 3:
        return "Early (Days 1–3)" if lang == "EN" else "Awal (Hari 1–3)"
    elif days <= 7:
        return "⚠️ Critical (Days 4–7)" if lang == "EN" else "⚠️ Kritikal (Hari 4–7)"
    else:
        return "Recovery (>7 days)" if lang == "EN" else "Pemulihan (>7 hari)"

def classify_wbc(wbc: int, lang: str) -> str:
    if wbc == 0:
        return "Not Entered" if lang == "EN" else "Tidak Dimasukkan"
    elif wbc < 4000:
        return "Low / Leukopenia (<4,000)" if lang == "EN" else "Rendah / Leukopenia (<4,000)"
    elif wbc <= 11000:
        return "Normal (4,000–11,000)"
    else:
        return "High (>11,000)" if lang == "EN" else "Tinggi (>11,000)"

def classify_platelet(platelet: int, lang: str) -> str:
    if platelet == 0:
        return "Not Entered" if lang == "EN" else "Tidak Dimasukkan"
    elif platelet < 50000:
        return "🚨 Very Low (<50,000)" if lang == "EN" else "🚨 Sangat Rendah (<50,000)"
    elif platelet <= 100000:
        return "⚠️ Low (50,000–100,000)" if lang == "EN" else "⚠️ Rendah (50,000–100,000)"
    elif platelet <= 150000:
        return "Borderline (100,001–150,000)" if lang == "EN" else "Sedikit Rendah (100,001–150,000)"
    else:
        return "Normal (>150,000)"

# ==================== 110-RULE DENGUE & MALARIA EVALUATION ENGINE ====================
def evaluate_dengue_and_malaria(data: dict, lang: str) -> dict:
    fired_rules = []
    notes = []

    age = data["age"]
    area_type = data["area_type"]
    ever_dengue = data["ever_dengue"]
    ever_malaria = data["ever_malaria"]
    household_exp = data["household_dengue_exposure_14d"]
    stagnant_water = data["stagnant_water"]
    forest_travel = data["forest_travel"]

    fever_bool = data["fever_bool"]
    fever_days = data["fever_days"]
    max_temp_c = data["max_temperature_c"]
    cyclic_fever = data["cyclic_fever"] == "Yes"

    headache_sev = data["headache_severity"]
    headache_bool = data["headache_bool"] or (headache_sev >= 4)
    retro_orbital = data["retro_orbital_pain"]
    muscle_pain = data["muscle_pain"]
    joint_pain = data["joint_pain"]
    muscle_bool = data["muscle_pain_bool"] or (muscle_pain >= 1)
    joint_bool = joint_pain >= 1

    early_nausea = data["early_nausea"] == "Yes"
    early_fatigue = data["early_fatigue"] == "Yes"
    early_appetite_loss = data["early_appetite_loss"] == "Yes"
    early_abdominal_pain = data["early_abdominal_pain"] == "Yes"
    early_bleeding = data["early_bleeding"] == "Yes"
    early_rash = data["early_rash"] == "Yes"
    rash_noticed = data["rash_noticed"] == "Yes"
    rash_bool = early_rash or rash_noticed
    early_chills = data["early_chills"] == "Yes"
    early_sweating = data["early_sweating"] == "Yes"
    early_diarrhea = data["early_diarrhea"] == "Yes"
    malaria_severe = data["malaria_severe_signs"] == "Yes"

    vomiting_per_day = data["vomiting_per_day"]
    vomiting_bool = data["vomiting_bool"] and (vomiting_per_day > 0)

    has_labs = data["include_labs"]
    platelet = data["platelet_count"]
    wbc = data["wbc_count"]
    hct_idx = data["haematocrit_hct_idx"]
    malaria_rdt_idx = data["malaria_rdt_idx"]

    # --- GROUP 1: AGE & VULNERABILITY (H1 - H6) ---
    high_risk_age = age < 1 or age > 60
    if age < 1:
        fired_rules.append("H1: Age < 1 year -> Infant high-risk group.")
    elif age <= 12:
        fired_rules.append("H2: Age 1–12 years -> Child age group.")
    elif age <= 60:
        fired_rules.append("H3: Age 13–60 years -> Teen / Adult age group.")
    else:
        fired_rules.append("H4: Age > 60 years -> Senior high-risk group.")

    if high_risk_age:
        fired_rules.append("H5: High-risk age detected -> Closer medical supervision advised.")
        notes.append(
            "Babies under 1 year and seniors over 60 need closer doctor supervision."
            if lang == "EN"
            else "Bayi bawah 1 tahun dan warga emas melebihi 60 tahun perlukan pemantauan doktor lebih rapi."
        )
    if age < 1 and fever_bool:
        fired_rules.append("H6: Infant (<1 yr) with active fever -> Escalate to pediatric review.")

    # --- GROUP 2: HISTORY, EXPOSURE & ENVIRONMENT (H7 - H26, H109 - H110) ---
    if ever_dengue == "Yes":
        fired_rules.append("H7: Previous dengue = Yes -> Secondary dengue risk (higher severity).")
        notes.append(
            "Because you had dengue before, a second infection can be more serious—monitor closely."
            if lang == "EN"
            else "Oleh kerana anda pernah menghidap denggi, jangkitan kedua boleh jadi lebih serius—pantau rapi."
        )
    elif ever_dengue == "Unknown":
        fired_rules.append("H8: Previous dengue = Not Sure -> Unconfirmed history risk factor.")
    else:
        fired_rules.append("H9: Previous dengue = No -> No prior dengue recorded.")

    if ever_malaria == "Yes":
        fired_rules.append("H109 [Malaria]: Previous malaria = Yes -> Possible relapse or re-infection risk.")
        notes.append(
            "Because you had malaria before, mention your past history to the doctor (possible relapse or re-infection)."
            if lang == "EN"
            else "Oleh kerana anda pernah menghidap malaria sebelum ini, maklumkan sejarah tersebut kepada doktor."
        )
    elif ever_malaria == "Unknown":
        fired_rules.append("H110 [Malaria]: Previous malaria = Not Sure -> Unconfirmed malaria history.")

    if household_exp == "Yes":
        fired_rules.append("H10: Household dengue exposure (14d) = Yes -> Recent close contact.")
    elif household_exp == "Unknown":
        fired_rules.append("H11: Household dengue exposure (14d) = Not Sure -> Uncertain contact.")
    else:
        fired_rules.append("H12: Household dengue exposure (14d) = No -> No known close contact.")

    if stagnant_water == "Yes":
        fired_rules.append("H13: Stagnant water = Yes -> Aedes breeding hazard nearby.")
    elif stagnant_water == "Unknown":
        fired_rules.append("H14: Stagnant water = Not Sure -> Unverified environmental risk.")
    else:
        fired_rules.append("H15: Stagnant water = No -> No visible stagnant water.")

    if household_exp == "Yes" and stagnant_water == "Yes":
        fired_rules.append("H16: Household exposure + stagnant water -> High dengue environmental risk.")
    if household_exp == "Unknown" and stagnant_water == "Yes":
        fired_rules.append("H17: Unsure household exposure + stagnant water -> Moderate environmental caution.")
    if household_exp == "Yes" and ever_dengue == "Yes":
        fired_rules.append("H18: Close exposure + prior dengue -> Priority screening recommended.")
    if area_type == 0 and stagnant_water == "Yes":
        fired_rules.append("H19: Urban area + stagnant water -> High urban Aedes transmission risk.")
    if area_type == 1 and household_exp == "Yes":
        fired_rules.append("H20: Semi-urban area + household exposure -> Active neighbourhood cluster risk.")
    if area_type == 2 and fever_bool:
        fired_rules.append("H21: Rural area + fever -> Screen for both dengue and malaria.")
    if forest_travel == "Yes":
        fired_rules.append("H22 [Malaria]: Forest/interior travel (30d) = Yes -> Elevated malaria exposure risk.")
    elif forest_travel == "Unknown":
        fired_rules.append("H23 [Malaria]: Forest/interior travel (30d) = Not Sure -> Uncertain malaria travel exposure.")
    else:
        fired_rules.append("H24 [Malaria]: Forest/interior travel (30d) = No -> Low travel malaria risk.")

    # --- GROUP 3: FEVER & TEMPERATURE PHASES (H25 - H38) ---
    if not fever_bool:
        fired_rules.append("H25: Fever = No -> Default temp 37.0°C, 0 days.")
    else:
        if max_temp_c < 38.0:
            fired_rules.append("H26: Fever checked, temp < 38.0°C -> Low-grade / subjective fever.")
        elif max_temp_c <= 38.9:
            fired_rules.append("H27: Temp 38.0–38.9°C -> Moderate fever.")
        else:
            fired_rules.append("H28: Temp >= 39.0°C -> High fever.")
        if max_temp_c >= 40.0:
            fired_rules.append("H29: Temp >= 40.0°C -> Very high fever; risk of dehydration.")

        if 1 <= fever_days <= 3:
            fired_rules.append("H30: Fever Days 1–3 -> Early / Febrile phase (ideal for NS1 test).")
        elif 4 <= fever_days <= 7:
            fired_rules.append("H31: Fever Days 4–7 -> Critical watch phase (monitor warning signs).")
        elif fever_days > 7:
            fired_rules.append("H32: Fever > 7 days -> Prolonged / recovery phase.")

        if fever_days > 0 and max_temp_c >= 38.0:
            fired_rules.append("H33: Active fever duration + high temp -> Confirmed febrile illness.")
        if fever_days >= 4 and early_fatigue:
            fired_rules.append("H34: Critical phase (Day 4+) + fatigue -> Watch closely for leakage.")

    if cyclic_fever:
        fired_rules.append("H35 [Malaria]: Cyclic fever pattern = Yes -> Classic malaria periodic fever clue.")
    if not fever_bool and early_chills:
        fired_rules.append("H36: No fever yet + chills -> Early fever may be developing.")
    if fever_bool and early_chills:
        fired_rules.append("H37: Fever + chills -> Acute infectious syndrome (dengue or malaria).")
    if fever_bool and early_sweating:
        fired_rules.append("H38 [Malaria]: Fever + excessive sweating -> Strong malaria clue.")

    # --- GROUP 4: PAIN & MUSCULOSKELETAL (H39 - H50) ---
    if not data["headache_bool"]:
        fired_rules.append("H39: Headache = No -> Severity 0.")
    else:
        if 1 <= headache_sev <= 3:
            fired_rules.append("H40: Headache severity 1–3 -> Mild headache.")
        elif 4 <= headache_sev <= 6:
            fired_rules.append("H41: Headache severity 4–6 -> Moderate headache.")
        elif headache_sev >= 7:
            fired_rules.append("H42: Headache severity 7–10 -> Severe headache.")

    if retro_orbital >= 4:
        fired_rules.append("H43: Retro-orbital pain >= 4 -> Classic dengue behind-the-eye pain.")
    if retro_orbital >= 7:
        fired_rules.append("H44: Retro-orbital pain >= 7 -> Severe behind-the-eye pain.")

    if not data["muscle_pain_bool"]:
        fired_rules.append("H45: Muscle pain = No -> Severity 0.")
    else:
        if 1 <= muscle_pain <= 3:
            fired_rules.append("H46: Muscle pain 1–3 -> Mild body ache.")
        elif 4 <= muscle_pain <= 6:
            fired_rules.append("H47: Muscle pain 4–6 -> Moderate muscle pain.")
        elif muscle_pain >= 7:
            fired_rules.append("H48: Muscle pain 7–10 -> Severe muscle pain (breakbone-like).")

    if joint_pain >= 1:
        fired_rules.append("H49: Joint pain >= 1 -> Arthralgia present.")
    if headache_sev > 0 and muscle_pain > 0 and joint_pain > 0:
        fired_rules.append("H50: Headache + muscle + joint pain -> Full dengue pain triad.")

    # --- GROUP 5: DENGUE SYMPTOM COMBINATIONS (H51 - H65) ---
    if fever_bool and headache_bool and muscle_bool:
        fired_rules.append("H51: Fever + headache + muscle pain -> Classic dengue symptom triad.")
    if fever_bool and headache_bool:
        fired_rules.append("H52: Fever + headache -> Dengue assessment combination.")
    if fever_bool and muscle_bool:
        fired_rules.append("H53: Fever + muscle pain -> Dengue assessment combination.")
    if fever_bool and joint_bool:
        fired_rules.append("H54: Fever + joint pain -> Dengue assessment combination.")
    if fever_bool and retro_orbital >= 4:
        fired_rules.append("H55: Fever + retro-orbital pain -> Strong dengue indicator.")
    if fever_bool and rash_bool:
        fired_rules.append("H56: Fever + rash -> Classic dengue skin pattern.")
    if fever_bool and vomiting_bool:
        fired_rules.append("H57: Fever + vomiting -> Flag for dehydration & dengue review.")
    if fever_bool and early_nausea:
        fired_rules.append("H58: Fever + nausea -> Common early dengue pattern.")
    if early_nausea and early_fatigue and early_appetite_loss:
        fired_rules.append("H59: Nausea + fatigue + appetite loss -> Early dengue GI/energy trio.")
    if early_nausea and early_appetite_loss:
        fired_rules.append("H60: Nausea + appetite loss -> Reduced intake risk.")
    if early_nausea and early_fatigue:
        fired_rules.append("H61: Nausea + fatigue -> Combined early symptom pattern.")
    if early_fatigue and early_appetite_loss:
        fired_rules.append("H62: Fatigue + appetite loss -> Systemic viral symptom pair.")
    if rash_bool and vomiting_bool:
        fired_rules.append("H63: Rash + vomiting -> Notable dengue symptom combination.")
    if early_diarrhea and vomiting_bool:
        fired_rules.append("H64: Diarrhea + vomiting -> High fluid loss risk; use ORS.")
    if not fever_bool and not headache_bool:
        fired_rules.append("H65: No fever & no headache recorded.")

    # --- GROUP 6: MALARIA SYMPTOM COMBINATIONS (H66 - H80) ---
    if fever_bool and early_chills and early_sweating:
        fired_rules.append("H66 [Malaria]: Fever + chills + sweating -> Classic malaria paroxysm triad.")
    if fever_bool and headache_bool and early_chills:
        fired_rules.append("H67 [Malaria]: Fever + headache + chills -> Strong malaria screening pattern.")
    if fever_bool and early_sweating and early_fatigue:
        fired_rules.append("H68 [Malaria]: Fever + sweating + fatigue -> Systemic malaria pattern.")
    if early_chills and early_sweating:
        fired_rules.append("H69 [Malaria]: Chills + sweating -> Classic malaria hot/cold cycle pair.")
    if fever_bool and early_sweating and (early_nausea or vomiting_bool):
        fired_rules.append("H70 [Malaria]: Fever + sweating + nausea/vomiting -> GI malaria presentation.")
    if fever_bool and early_diarrhea and early_chills:
        fired_rules.append("H71 [Malaria]: Fever + diarrhea + chills -> Consider malaria differential.")
    if fever_bool and muscle_bool and early_sweating:
        fired_rules.append("H72 [Malaria]: Fever + muscle pain + sweating -> Common malaria cluster.")
    if headache_bool and early_fatigue and early_chills:
        fired_rules.append("H73 [Malaria]: Headache + fatigue + chills -> Viral/malarial pattern.")
    if forest_travel == "Yes" and fever_bool:
        fired_rules.append("H74 [Malaria]: Forest/rural travel + fever -> Request urgent BFMP/RDT.")
    if forest_travel == "Yes" and early_chills and early_sweating:
        fired_rules.append("H75 [Malaria]: Forest/rural travel + chills + sweating -> High malaria suspicion.")
    if cyclic_fever and early_chills:
        fired_rules.append("H76 [Malaria]: Cyclic fever + chills -> Periodic malaria pattern.")
    if cyclic_fever and early_sweating:
        fired_rules.append("H77 [Malaria]: Cyclic fever + sweating -> Periodic defervescence clue.")
    if malaria_severe:
        fired_rules.append("H78 [Malaria]: Severe malaria signs present -> Medical emergency (RED).")
    if not early_chills and not early_sweating:
        fired_rules.append("H79 [Malaria]: No chills & no sweating recorded.")
    if not forest_travel == "Yes" and not cyclic_fever and not early_sweating:
        fired_rules.append("H80 [Malaria]: Low malaria-specific risk profile.")

    # --- GROUP 7: SKIN RASH, BLEEDING & WARNING SIGNS (H81 - H92) ---
    if early_rash and rash_noticed:
        fired_rules.append("H81: Skin rash confirmed by user + doctor/family.")
    elif early_rash or rash_noticed:
        fired_rules.append("H82: Dengue-like skin rash reported.")
    else:
        fired_rules.append("H83: No skin rash reported.")

    if rash_bool and fever_days >= 4:
        fired_rules.append("H84: Rash on Day 4+ -> Typical late/recovery dengue rash.")
    if early_bleeding:
        fired_rules.append("H85: Bleeding signs = Yes -> Severe dengue warning sign.")
    if early_bleeding and fever_bool:
        fired_rules.append("H86: Bleeding + active fever -> Urgent hospital evaluation.")
    if early_bleeding and rash_bool:
        fired_rules.append("H87: Bleeding + rash -> Possible petechiae / hemorrhagic signs.")

    persistent_vomiting = vomiting_bool and vomiting_per_day >= 3
    if vomiting_bool and 1 <= vomiting_per_day <= 2:
        fired_rules.append("H88: Mild vomiting (1–2x/24h).")
    elif persistent_vomiting:
        fired_rules.append("H89: Persistent vomiting (>=3x/24h) -> Dengue warning sign.")

    if early_abdominal_pain:
        fired_rules.append("H90: Abdominal/tummy pain = Yes -> Dengue warning sign.")
    if early_abdominal_pain and early_nausea:
        fired_rules.append("H91: Abdominal pain + nausea -> GI warning sign pair.")
    if early_abdominal_pain and vomiting_bool:
        fired_rules.append("H92: Abdominal pain + vomiting -> Plasma leakage / dehydration watch.")

    # --- GROUP 8: BLOOD TESTS / LABS (H93 - H102) ---
    if has_labs:
        if platelet == 0:
            fired_rules.append("H93: Platelet count not entered.")
        elif platelet < 50000:
            fired_rules.append("H94: Platelets < 50,000 -> Critical thrombocytopenia (RED).")
        elif platelet <= 100000:
            fired_rules.append("H95: Platelets 50,000–100,000 -> Low warning sign (ORANGE).")
        elif platelet <= 150000:
            fired_rules.append("H96: Platelets 100,001–150,000 -> Borderline low.")
        else:
            fired_rules.append("H97: Platelets > 150,000 -> Normal.")

        if wbc > 0 and wbc < 4000:
            fired_rules.append("H98: WBC < 4,000 -> Leukopenia (supports dengue diagnosis).")
        elif wbc > 11000:
            fired_rules.append("H99: WBC > 11,000 -> Elevated WBC.")

        if hct_idx == 1:
            fired_rules.append("H100: HCT rise 10–19% -> Monitor haemoconcentration closely.")
        elif hct_idx == 2:
            fired_rules.append("H101: HCT rise >= 20% -> Significant plasma leakage (RED).")

        if malaria_rdt_idx == 2:
            fired_rules.append("H102 [Malaria]: BFMP/RDT = Positive -> Confirmed malaria infection (RED).")
        elif malaria_rdt_idx == 1:
            fired_rules.append("H102b [Malaria]: BFMP/RDT = Negative -> Repeat test if fever persists.")

    # --- DENGUE WARNING SIGNS & TRIAGE (H103 - H105) ---
    warning_signs = []
    if persistent_vomiting:
        warning_signs.append(f"Frequent Vomiting ({vomiting_per_day}x/day)" if lang == "EN" else f"Muntah Kerap ({vomiting_per_day}x/hari)")
    if early_abdominal_pain:
        warning_signs.append("Stomach / Tummy Pain" if lang == "EN" else "Sakit Perut")
    if early_bleeding:
        warning_signs.append("Bleeding Signs" if lang == "EN" else "Tanda Pendarahan")
    if malaria_severe:
        warning_signs.append("Severe Malaria Signs" if lang == "EN" else "Tanda Malaria Teruk")
    if has_labs and platelet > 0 and platelet <= 100000:
        warning_signs.append(f"Low Platelets ({platelet:,} /uL)" if lang == "EN" else f"Platelet Rendah ({platelet:,} /uL)")
    if has_labs and hct_idx == 2:
        warning_signs.append("Very Thick Blood (HCT ≥20%)" if lang == "EN" else "Darah Pekat (HCT ≥20%)")
    if has_labs and malaria_rdt_idx == 2:
        warning_signs.append("Malaria RDT/BFMP Positive" if lang == "EN" else "Ujian Malaria Positif")

    severe_dengue = early_bleeding or (has_labs and ((platelet > 0 and platelet < 50000) or hct_idx == 2))
    dengue_warning_count = sum([
        persistent_vomiting,
        early_abdominal_pain,
        early_bleeding,
        has_labs and platelet > 0 and platelet <= 100000,
        has_labs and hct_idx == 2,
    ])
    dengue_indicators = sum([
        fever_bool, headache_bool, muscle_bool, joint_bool, retro_orbital >= 4,
        rash_bool, early_nausea, early_fatigue, early_appetite_loss,
        household_exp == "Yes", stagnant_water == "Yes",
    ])

    if severe_dengue:
        dengue_color = "triage-red"
        dengue_dx = "🚨 HIGH RISK: Severe Dengue" if lang == "EN" else "🚨 RISIKO TINGGI: Denggi Teruk"
        dengue_triage = "Go to Hospital Emergency NOW / Call 999" if lang == "EN" else "Ke Jabatan Kecemasan SEGERA / Hubungi 999"
        dengue_advice = "Serious warning signs detected. Do not wait at home." if lang == "EN" else "Tanda amaran serius dikesan. Jangan tunggu di rumah."
        fired_rules.append("H103 [Dengue Triage]: RED -> Immediate emergency care.")
    elif dengue_warning_count > 0 or high_risk_age:
        dengue_color = "triage-orange"
        dengue_dx = "⚠️ MODERATE-HIGH: Warning Signs" if lang == "EN" else "⚠️ SEDERHANA-TINGGI: Tanda Amaran"
        dengue_triage = "See a Doctor Today at Hospital / Klinik Kesihatan" if lang == "EN" else "Jumpa Doktor Hari Ini di Hospital / Klinik Kesihatan"
        dengue_advice = "Doctor examination and blood count monitoring needed today." if lang == "EN" else "Pemeriksaan doktor & ujian darah diperlukan hari ini."
        fired_rules.append("H103 [Dengue Triage]: ORANGE -> Urgent clinic/hospital visit today.")
    elif dengue_indicators >= 3 or (fever_bool and (headache_bool or muscle_bool or retro_orbital >= 4)):
        dengue_color = "triage-yellow"
        dengue_dx = "🟡 PROBABLE DENGUE" if lang == "EN" else "🟡 KEMUNGKINAN DENGGI"
        dengue_triage = "Get Dengue Blood Test (NS1 / FBC) at Clinic" if lang == "EN" else "Buat Ujian Darah Denggi (NS1 / FBC) di Klinik"
        dengue_advice = "Drink plenty of fluids/ORS, rest, and watch Days 4–7 closely." if lang == "EN" else "Minum banyak air/ORS, rehat, dan pantau Hari ke-4–7."
        fired_rules.append("H104 [Dengue Triage]: YELLOW -> Probable dengue; clinic test advised.")
    else:
        dengue_color = "triage-green"
        dengue_dx = "🟢 LOW DENGUE RISK" if lang == "EN" else "🟢 RISIKO DENGGI RENDAH"
        dengue_triage = "Home Care, Rest & Fluids" if lang == "EN" else "Penjagaan di Rumah, Rehat & Air"
        dengue_advice = "Low dengue likelihood now. Monitor for new fever." if lang == "EN" else "Risiko denggi rendah buat masa ini. Pantau jika demam baru muncul."
        fired_rules.append("H105 [Dengue Triage]: GREEN -> Low risk.")

    # --- MALARIA TRIAGE (H106 - H108) ---
    malaria_score = sum([
        fever_bool, headache_bool, early_chills, early_sweating,
        early_fatigue, early_nausea, vomiting_bool, muscle_bool, early_diarrhea,
        cyclic_fever, forest_travel == "Yes", ever_malaria == "Yes",
    ])
    confirmed_or_severe_malaria = malaria_severe or (has_labs and malaria_rdt_idx == 2)

    if confirmed_or_severe_malaria:
        malaria_color = "triage-red"
        malaria_dx = "🚨 HIGH RISK: Severe / Positive Malaria" if lang == "EN" else "🚨 RISIKO TINGGI: Malaria Teruk / Positif"
        malaria_triage = "Go to Hospital Emergency NOW / Call 999" if lang == "EN" else "Ke Jabatan Kecemasan SEGERA / Hubungi 999"
        malaria_advice = "Urgent anti-malarial treatment & hospital admission required." if lang == "EN" else "Rawatan anti-malaria segera & kemasukan wad diperlukan."
        fired_rules.append("H106 [Malaria Triage]: RED -> Confirmed or severe malaria emergency.")
    elif (fever_bool and early_chills and early_sweating) or (forest_travel == "Yes" and fever_bool) or malaria_score >= 5:
        malaria_color = "triage-orange" if (forest_travel == "Yes" and fever_bool) else "triage-yellow"
        malaria_dx = "⚠️ PROBABLE MALARIA" if lang == "EN" else "⚠️ KEMUNGKINAN MALARIA"
        malaria_triage = "Request BFMP / RDT Blood Film Test Today" if lang == "EN" else "Minta Ujian Filem Darah BFMP / RDT Hari Ini"
        malaria_advice = "Tell the triage nurse about your chills, sweating, or rural/forest travel." if lang == "EN" else "Maklumkan jururawat tentang menggigil, berpeluh atau perjalanan ke hutan/pedalaman."
        fired_rules.append("H107 [Malaria Triage]: PROBABLE -> Urgent BFMP/RDT malaria testing.")
    else:
        malaria_color = "triage-green"
        malaria_dx = "🟢 LOW MALARIA RISK" if lang == "EN" else "🟢 RISIKO MALARIA RENDAH"
        malaria_triage = "Low Suspicion — Rest & Monitor" if lang == "EN" else "Risiko Rendah — Rehat & Pantau"
        malaria_advice = "No classic malaria pattern detected right now." if lang == "EN" else "Tiada corak malaria klasik dikesan buat masa ini."
        fired_rules.append("H108 [Malaria Triage]: GREEN -> Low risk.")

    is_high_risk = (dengue_color in ("triage-red", "triage-orange")) or (malaria_color in ("triage-red", "triage-orange"))
    is_moderate_dengue = dengue_color == "triage-yellow"
    is_moderate_malaria = malaria_color == "triage-yellow"

    return {
        "dengue": {"dx": dengue_dx, "triage": dengue_triage, "advice": dengue_advice, "color": dengue_color},
        "malaria": {"dx": malaria_dx, "triage": malaria_triage, "advice": malaria_advice, "color": malaria_color},
        "warning_signs": warning_signs,
        "notes": notes,
        "fired_rules": fired_rules,
        "is_high_risk": is_high_risk,
        "is_moderate_dengue": is_moderate_dengue,
        "is_moderate_malaria": is_moderate_malaria,
    }


# ==================== TOP CONTROL BAR (REAL FLAGS + THEME) ====================
bar1, bar2, bar3 = st.columns([2.2, 1.8, 1.2])
with bar1:
    active_flag = GB_FLAG if lang == "EN" else MY_FLAG
    active_text = "English" if lang == "EN" else "Bahasa Melayu"
    mode_text = "Dark" if is_dark else "Light"
    st.markdown(
        f'<div class="flag-badge"><img src="{active_flag}" alt="flag"> {active_text} &nbsp;·&nbsp; {"🌙" if is_dark else "☀️"} {mode_text}</div>',
        unsafe_allow_html=True,
    )
with bar2:
    if st.button(f"{t['switch_lang_btn']}"):
        st.session_state.lang = "MS" if lang == "EN" else "EN"
        st.rerun()
with bar3:
    if st.button(t["light_btn"] if is_dark else t["dark_btn"]):
        st.session_state.theme = "light" if is_dark else "dark"
        st.rerun()

# Header + Encouraging Opening Banner
st.markdown(
    f'<div class="hospital-header"><h1 style="color:#ffffff !important;">{t["title"]}</h1><p style="color:#ffffff !important;">{t["subtitle"]}</p></div>',
    unsafe_allow_html=True,
)
st.markdown(f'<div class="praise-banner">{t["praise"]}</div>', unsafe_allow_html=True)

# ==================== HEALTH INFORMATION HUB (BALANCED 2x2 DROPDOWNS) ====================
if st.session_state.step == 1:
    st.markdown(f'<div class="hub-pill">{t["hub_title"]}</div>', unsafe_allow_html=True)
    if st.button(t["hub_toggle_hide"] if st.session_state.show_info_hub else t["hub_toggle_show"], key="toggle_hub_btn"):
        st.session_state.show_info_hub = not st.session_state.show_info_hub
        st.rerun()

    if st.session_state.show_info_hub:
        # Row 1: Quick Visual Guides (2 equal dropdowns side-by-side)
        g_left, g_right = st.columns(2)
        with g_left:
            with st.expander("🦟 Dengue vs. Malaria Comparison", expanded=False):
                poster_main = find_image("dengue_malaria_symptoms_poster.jpg")
                if poster_main:
                    st.image(poster_main, caption="Side-by-Side Comparison", width="stretch")
                else:
                    st.warning("Missing image: `dengue_malaria_symptoms_poster.jpg`")
                img_bite = find_image("mosquito_bite_difference.jpg")
                if img_bite:
                    st.image(img_bite, caption="Anopheles vs. Aedes Biting Patterns", width="stretch")
                else:
                    st.warning("Missing image: `mosquito_bite_difference.jpg`")
        with g_right:
            with st.expander("📖 A Tale of Two Mosquitoes", expanded=False):
                img_tale = find_image("a_tale_of_two_mosquito.jpg")
                if img_tale:
                    st.image(img_tale, width="stretch")
                else:
                    st.warning("Missing image: `a_tale_of_two_mosquito.jpg`")

        # Row 2: Detailed Symptom Posters (Dengue & Malaria side-by-side in separate dropdowns)
        s_left, s_right = st.columns(2)
        with s_left:
            with st.expander("🔴 Dengue Symptoms Poster", expanded=False):
                img_dsym = find_image("dengue_symptoms.jpg")
                if img_dsym:
                    st.image(img_dsym, caption="Symptoms of Dengue Fever", width="stretch")
                else:
                    st.warning("Missing image: `dengue_symptoms.jpg`")
        with s_right:
            with st.expander("🔵 Malaria Symptoms Poster", expanded=False):
                img_msym = find_image("malaria_symptoms.jpg")
                if img_msym:
                    st.image(img_msym, caption="Symptoms of Malaria", width="stretch")
                else:
                    st.warning("Missing image: `malaria_symptoms.jpg`")

progress_val = min(st.session_state.step, 4) / 4.0
st.progress(progress_val)
st.write(f"**{t['step_label'].format(step=min(st.session_state.step, 4))}**")


# ==================== STEP 1: DEMOGRAPHICS & LOCATION ====================
if st.session_state.step == 1:
    st.markdown(f'<div class="step-card"><h3>{t["step1_title"]}</h3><p>{t["step1_desc"]}</p></div>', unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        age = st.number_input(t["age"], min_value=0, max_value=120, value=st.session_state.age)
    with c2:
        gender = st.radio(
            t["gender"],
            options=[0, 1],
            format_func=lambda i: t["gender_opts"][i],
            index=st.session_state.gender,
            horizontal=True,
        )

    st.markdown("---")
    state_list = [t["select_state_ph"]] + list(MALAYSIA_LOCATIONS.keys())
    prev_state = st.session_state.state if st.session_state.state in MALAYSIA_LOCATIONS else t["select_state_ph"]
    selected_state = st.selectbox(t["state"], state_list, index=state_list.index(prev_state))

    if selected_state != t["select_state_ph"]:
        city_dict = MALAYSIA_LOCATIONS[selected_state]
        city_list = [t["select_city_ph"]] + list(city_dict.keys())
        prev_city = st.session_state.city if st.session_state.city in city_dict else t["select_city_ph"]
        selected_city = st.selectbox(t["city"], city_list, index=city_list.index(prev_city))
    else:
        selected_city = st.selectbox(t["city"], [t["select_city_ph"]], disabled=True)

    if selected_state != t["select_state_ph"] and selected_city != t["select_city_ph"]:
        dist_items = MALAYSIA_LOCATIONS[selected_state][selected_city]
        dist_list = [t["select_district_ph"]] + dist_items
        prev_dist = st.session_state.district if st.session_state.district in dist_items else t["select_district_ph"]
        selected_district = st.selectbox(t["district"], dist_list, index=dist_list.index(prev_dist))
    else:
        selected_district = st.selectbox(t["district"], [t["select_district_ph"]], disabled=True)

    area_type = st.selectbox(
        t["area_type"],
        options=[None, 0, 1, 2],
        format_func=lambda i: ("-- Select --" if lang == "EN" else "-- Pilih --") if i is None else t["area_opts"][i],
        index=0 if st.session_state.area_type is None else st.session_state.area_type + 1,
    )

    st.markdown("---")
    ever_dengue = st.radio(t["ever_dengue"], [0, 1, 2], format_func=lambda i: t["yes_no_unk"][i], index=st.session_state.ever_dengue, horizontal=True)
    ever_malaria = st.radio(t["ever_malaria"], [0, 1, 2], format_func=lambda i: t["yes_no_unk"][i], index=st.session_state.ever_malaria, horizontal=True)
    household_exp = st.radio(t["household_exp"], [0, 1, 2], format_func=lambda i: t["yes_no_unk"][i], index=st.session_state.household_exp, horizontal=True)
    stagnant_water = st.radio(t["stagnant_water"], [0, 1, 2], format_func=lambda i: t["yes_no_unk"][i], index=st.session_state.stagnant_water, horizontal=True)
    forest_travel = st.radio(t["forest_travel"], [0, 1, 2], format_func=lambda i: t["yes_no_unk"][i], index=st.session_state.forest_travel, horizontal=True)

    st.session_state.age = age
    st.session_state.gender = gender
    st.session_state.state = selected_state if selected_state != t["select_state_ph"] else None
    st.session_state.city = selected_city if selected_city != t["select_city_ph"] else None
    st.session_state.district = selected_district if selected_district != t["select_district_ph"] else None
    st.session_state.area_type = area_type
    st.session_state.ever_dengue = ever_dengue
    st.session_state.ever_malaria = ever_malaria
    st.session_state.household_exp = household_exp
    st.session_state.stagnant_water = stagnant_water
    st.session_state.forest_travel = forest_travel

    st.markdown("---")
    if st.button(t["next_step2"]):
        missing = []
        if gender is None:
            missing.append(t["gender"])
        if selected_state == t["select_state_ph"]:
            missing.append(t["state"])
        if selected_city == t["select_city_ph"]:
            missing.append(t["city"])
        if selected_district == t["select_district_ph"]:
            missing.append(t["district"])
        if area_type is None:
            missing.append(t["area_type"])
        if ever_dengue is None:
            missing.append(t["ever_dengue"])
        if ever_malaria is None:
            missing.append(t["ever_malaria"])
        if household_exp is None:
            missing.append(t["household_exp"])
        if stagnant_water is None:
            missing.append(t["stagnant_water"])
        if forest_travel is None:
            missing.append(t["forest_travel"])

        if missing:
            st.error(t["err_missing"].format(fields=", ".join(missing)))
        else:
            st.session_state.step = 2
            st.rerun()


# ==================== STEP 2: FEVER & PAIN SYMPTOMS ====================
elif st.session_state.step == 2:
    st.markdown(f'<div class="step-card"><h3>{t["step2_title"]}</h3><p>{t["step2_desc"]}</p></div>', unsafe_allow_html=True)

    fever_bool = st.checkbox(t["fever_bool"], value=st.session_state.fever_bool)
    if fever_bool:
        fc1, fc2 = st.columns(2)
        with fc1:
            fever_days = st.number_input(t["fever_days"], min_value=1, max_value=30, value=max(1, st.session_state.fever_days))
        with fc2:
            max_temperature_c = st.number_input(
                t["max_temp"], min_value=35.0, max_value=45.0, step=0.1, value=float(st.session_state.max_temperature_c)
            )
        cyclic_fever = st.radio(
            t["cyclic_fever"],
            options=[0, 1],
            format_func=lambda i: t["yes_no"][i],
            index=st.session_state.cyclic_fever,
            horizontal=True,
        )
    else:
        fever_days = 0
        max_temperature_c = 37.0
        cyclic_fever = 0

    st.markdown("---")
    headache_bool = st.checkbox(t["headache_bool"], value=st.session_state.headache_bool)
    if headache_bool:
        headache_severity = st.slider(t["headache_sev"], min_value=0, max_value=10, value=st.session_state.headache_severity)
        retro_orbital_pain = st.slider(t["retro_pain"], min_value=0, max_value=10, value=st.session_state.retro_orbital_pain)
    else:
        headache_severity = 0
        retro_orbital_pain = 0

    st.markdown("---")
    muscle_pain_bool = st.checkbox(t["muscle_bool"], value=st.session_state.muscle_pain_bool)
    if muscle_pain_bool:
        muscle_pain = st.slider(t["muscle_sev"], min_value=0, max_value=10, value=st.session_state.muscle_pain)
        joint_pain = st.slider(t["joint_sev"], min_value=0, max_value=10, value=st.session_state.joint_pain)
    else:
        muscle_pain = 0
        joint_pain = 0

    st.session_state.fever_bool = fever_bool
    st.session_state.fever_days = fever_days if fever_bool else 1
    st.session_state.max_temperature_c = max_temperature_c
    st.session_state.cyclic_fever = cyclic_fever
    st.session_state.headache_bool = headache_bool
    st.session_state.headache_severity = headache_severity
    st.session_state.retro_orbital_pain = retro_orbital_pain
    st.session_state.muscle_pain_bool = muscle_pain_bool
    st.session_state.muscle_pain = muscle_pain
    st.session_state.joint_pain = joint_pain

    st.markdown("---")
    col1, col2 = st.columns(2)
    with col1:
        if st.button(t["back"]):
            st.session_state.step = 1
            st.rerun()
    with col2:
        if st.button(t["next_step3"]):
            if fever_bool and cyclic_fever is None:
                st.error(t["err_missing"].format(fields=t["cyclic_fever"]))
            else:
                st.session_state.step = 3
                st.rerun()


# ==================== STEP 3: OTHER SYMPTOMS & BLOOD TEST ====================
elif st.session_state.step == 3:
    st.markdown(f'<div class="step-card"><h3>{t["step3_title"]}</h3><p>{t["step3_desc"]}</p></div>', unsafe_allow_html=True)

    st.markdown(f"#### {t['stomach_group']}")
    sc1, sc2 = st.columns(2)
    with sc1:
        early_nausea = st.radio(t["nausea"], [0, 1], format_func=lambda i: t["yes_no"][i], index=st.session_state.early_nausea, horizontal=True)
    with sc2:
        vomiting_bool = st.checkbox(t["vomit_bool"], value=st.session_state.vomiting_bool)
        if vomiting_bool:
            vomiting_per_day = st.number_input(t["vomit_day"], min_value=1, max_value=30, value=max(1, st.session_state.vomiting_per_day))
        else:
            vomiting_per_day = 0

    st.markdown("---")
    st.markdown(f"#### {t['general_group']}")
    gc1, gc2 = st.columns(2)
    with gc1:
        early_fatigue = st.radio(t["fatigue"], [0, 1], format_func=lambda i: t["yes_no"][i], index=st.session_state.early_fatigue, horizontal=True)
        early_chills = st.radio(t["chills"], [0, 1], format_func=lambda i: t["yes_no"][i], index=st.session_state.early_chills, horizontal=True)
        early_diarrhea = st.radio(t["diarrhea"], [0, 1], format_func=lambda i: t["yes_no"][i], index=st.session_state.early_diarrhea, horizontal=True)
    with gc2:
        early_appetite = st.radio(t["appetite"], [0, 1], format_func=lambda i: t["yes_no"][i], index=st.session_state.early_appetite, horizontal=True)
        early_sweating = st.radio(t["sweating"], [0, 1], format_func=lambda i: t["yes_no"][i], index=st.session_state.early_sweating, horizontal=True)

    st.markdown("---")
    st.markdown(f"#### {t['warning_group']}")
    early_abdominal = st.radio(t["abdominal"], [0, 1], format_func=lambda i: t["yes_no"][i], index=st.session_state.early_abdominal, horizontal=True)
    st.markdown(f'<div class="warn-explain">{t["abdominal_help"]}</div>', unsafe_allow_html=True)

    early_bleeding = st.radio(t["bleeding"], [0, 1], format_func=lambda i: t["yes_no"][i], index=st.session_state.early_bleeding, horizontal=True)
    st.markdown(f'<div class="warn-explain">{t["bleeding_help"]}</div>', unsafe_allow_html=True)

    malaria_severe_signs = st.radio(t["malaria_severe"], [0, 1], format_func=lambda i: t["yes_no"][i], index=st.session_state.malaria_severe_signs, horizontal=True)

    st.markdown("---")
    st.markdown(f"#### {t['rash_group']}")
    early_rash = st.radio(t["rash"], [0, 1], format_func=lambda i: t["yes_no"][i], index=st.session_state.early_rash, horizontal=True)
    rash_noticed = st.radio(t["rash_noticed"], [0, 1], format_func=lambda i: t["yes_no"][i], index=st.session_state.rash_noticed, horizontal=True)

    btn_label = t["rash_btn_hide"] if st.session_state.show_rash_img else t["rash_btn_show"]
    if st.button(btn_label, key="toggle_rash_btn"):
        st.session_state.show_rash_img = not st.session_state.show_rash_img
        st.rerun()

    if st.session_state.show_rash_img:
        rash_path = find_image("dengue_rash_pic.png")
        if rash_path:
            st.image(rash_path, caption=t["rash_caption"], width=420)
        else:
            st.warning("Missing image: `dengue_rash_pic.png`. Place it in the same folder as `app.py`.")

    st.markdown("---")
    st.markdown(f"#### {t['lab_header']}")
    st.caption(t["lab_desc"])
    include_labs = st.checkbox(t["include_labs"], value=st.session_state.include_labs)

    platelet_count = st.session_state.platelet_count
    wbc_count = st.session_state.wbc_count
    haematocrit_hct_idx = st.session_state.haematocrit_hct_idx
    malaria_rdt_idx = st.session_state.malaria_rdt_idx

    if include_labs:
        lc1, lc2 = st.columns(2)
        with lc1:
            platelet_count = st.number_input(t["platelet"], min_value=0, max_value=1000000, step=5000, value=platelet_count)
        with lc2:
            wbc_count = st.number_input(t["wbc"], min_value=0, max_value=50000, step=500, value=wbc_count)
        haematocrit_hct_idx = st.selectbox(t["hct"], [0, 1, 2], format_func=lambda i: t["hct_opts"][i], index=haematocrit_hct_idx)
        malaria_rdt_idx = st.selectbox(t["malaria_rdt"], [0, 1, 2], format_func=lambda i: t["malaria_rdt_opts"][i], index=malaria_rdt_idx)

    st.session_state.early_nausea = early_nausea
    st.session_state.vomiting_bool = vomiting_bool
    st.session_state.vomiting_per_day = vomiting_per_day
    st.session_state.early_fatigue = early_fatigue
    st.session_state.early_appetite = early_appetite
    st.session_state.early_sweating = early_sweating
    st.session_state.early_chills = early_chills
    st.session_state.early_diarrhea = early_diarrhea
    st.session_state.early_abdominal = early_abdominal
    st.session_state.early_bleeding = early_bleeding
    st.session_state.malaria_severe_signs = malaria_severe_signs
    st.session_state.early_rash = early_rash
    st.session_state.rash_noticed = rash_noticed
    st.session_state.include_labs = include_labs
    st.session_state.platelet_count = platelet_count
    st.session_state.wbc_count = wbc_count
    st.session_state.haematocrit_hct_idx = haematocrit_hct_idx
    st.session_state.malaria_rdt_idx = malaria_rdt_idx

    st.markdown("---")
    col1, col2 = st.columns(2)
    with col1:
        if st.button(t["back"]):
            st.session_state.step = 2
            st.rerun()
    with col2:
        if st.button(t["run_eval"]):
            missing = []
            if early_nausea is None:
                missing.append(t["nausea"])
            if early_fatigue is None:
                missing.append(t["fatigue"])
            if early_appetite is None:
                missing.append(t["appetite"])
            if early_sweating is None:
                missing.append(t["sweating"])
            if early_chills is None:
                missing.append(t["chills"])
            if early_diarrhea is None:
                missing.append(t["diarrhea"])
            if early_abdominal is None:
                missing.append(t["abdominal"])
            if early_bleeding is None:
                missing.append(t["bleeding"])
            if malaria_severe_signs is None:
                missing.append(t["malaria_severe"])
            if early_rash is None:
                missing.append(t["rash"])
            if rash_noticed is None:
                missing.append(t["rash_noticed"])

            if missing:
                st.error(t["err_missing"].format(fields=", ".join(missing)))
            else:
                st.session_state.step = 4
                st.rerun()


# ==================== STEP 4: DUAL DENGUE & MALARIA RESULTS ====================
elif st.session_state.step == 4:
    st.subheader(t["step4_title"])

    yn_map = ["No", "Yes"]
    ynu_map = ["No", "Yes", "Unknown"]

    payload = {
        "age": st.session_state.age,
        "area_type": st.session_state.area_type,
        "ever_dengue": ynu_map[st.session_state.ever_dengue],
        "ever_malaria": ynu_map[st.session_state.ever_malaria],
        "household_dengue_exposure_14d": ynu_map[st.session_state.household_exp],
        "stagnant_water": ynu_map[st.session_state.stagnant_water],
        "forest_travel": ynu_map[st.session_state.forest_travel],
        "fever_bool": st.session_state.fever_bool,
        "fever_days": st.session_state.fever_days if st.session_state.fever_bool else 0,
        "max_temperature_c": st.session_state.max_temperature_c,
        "cyclic_fever": yn_map[st.session_state.cyclic_fever] if st.session_state.cyclic_fever is not None else "No",
        "headache_bool": st.session_state.headache_bool,
        "headache_severity": st.session_state.headache_severity,
        "retro_orbital_pain": st.session_state.retro_orbital_pain,
        "muscle_pain_bool": st.session_state.muscle_pain_bool,
        "muscle_pain": st.session_state.muscle_pain,
        "joint_pain": st.session_state.joint_pain,
        "early_nausea": yn_map[st.session_state.early_nausea],
        "early_fatigue": yn_map[st.session_state.early_fatigue],
        "early_appetite_loss": yn_map[st.session_state.early_appetite],
        "early_sweating": yn_map[st.session_state.early_sweating],
        "early_chills": yn_map[st.session_state.early_chills],
        "early_diarrhea": yn_map[st.session_state.early_diarrhea],
        "early_abdominal_pain": yn_map[st.session_state.early_abdominal],
        "early_bleeding": yn_map[st.session_state.early_bleeding],
        "malaria_severe_signs": yn_map[st.session_state.malaria_severe_signs],
        "early_rash": yn_map[st.session_state.early_rash],
        "rash_noticed": yn_map[st.session_state.rash_noticed],
        "vomiting_bool": st.session_state.vomiting_bool,
        "vomiting_per_day": st.session_state.vomiting_per_day,
        "include_labs": st.session_state.include_labs,
        "platelet_count": st.session_state.platelet_count,
        "wbc_count": st.session_state.wbc_count,
        "haematocrit_hct_idx": st.session_state.haematocrit_hct_idx,
        "malaria_rdt_idx": st.session_state.malaria_rdt_idx,
    }

    result = evaluate_dengue_and_malaria(payload, lang)

    # Side-by-side Dengue & Malaria Triage Cards
    r1, r2 = st.columns(2)
    with r1:
        d = result["dengue"]
        st.markdown(
            f'<div class="{d["color"]}">'
            f'<p style="font-size:12px; font-weight:700; text-transform:uppercase; margin:0 0 4px 0;">🦟 Dengue</p>'
            f'<h3 style="margin:0 0 8px 0;">{d["dx"]}</h3>'
            f'<p style="font-size:14px; font-weight:700; margin:0 0 6px 0;">🩺 {d["triage"]}</p>'
            f'<p style="font-size:13.5px; margin:0;">{d["advice"]}</p>'
            f'</div>',
            unsafe_allow_html=True,
        )
    with r2:
        m = result["malaria"]
        st.markdown(
            f'<div class="{m["color"]}">'
            f'<p style="font-size:12px; font-weight:700; text-transform:uppercase; margin:0 0 4px 0;">🦠 Malaria</p>'
            f'<h3 style="margin:0 0 8px 0;">{m["dx"]}</h3>'
            f'<p style="font-size:14px; font-weight:700; margin:0 0 6px 0;">🩺 {m["triage"]}</p>'
            f'<p style="font-size:13.5px; margin:0;">{m["advice"]}</p>'
            f'</div>',
            unsafe_allow_html=True,
        )

    if result["warning_signs"]:
        st.error(f"**{t['warning_header']}** " + " | ".join(result["warning_signs"]))
    for note in result["notes"]:
        st.info(f"ℹ️ {note}")

    # Visual Metric Snapshot Row
    m1, m2, m3 = st.columns(3)
    with m1:
        st.markdown(
            f'<div class="metric-card"><div class="metric-title">👤 {"Age Group" if lang=="EN" else "Kumpulan Umur"}</div>'
            f'<div class="metric-val">{classify_age_group(payload["age"], lang)}</div></div>',
            unsafe_allow_html=True,
        )
    with m2:
        st.markdown(
            f'<div class="metric-card"><div class="metric-title">🌡️ {"Fever Status" if lang=="EN" else "Status Demam"}</div>'
            f'<div class="metric-val">{classify_fever_status(payload["max_temperature_c"], payload["fever_bool"], lang)}</div></div>',
            unsafe_allow_html=True,
        )
    with m3:
        st.markdown(
            f'<div class="metric-card"><div class="metric-title">📅 {"Fever Phase" if lang=="EN" else "Fasa Demam"}</div>'
            f'<div class="metric-val">{classify_fever_phase(payload["fever_days"], payload["fever_bool"], lang)}</div></div>',
            unsafe_allow_html=True,
        )

    # Auto-Show Warning Poster (ORANGE / RED)
    if result["is_high_risk"]:
        warn_img = find_image("dengue_warning.jpg")
        if warn_img:
            st.markdown("#### 🚨 Emergency Warning Signs Guide")
            st.image(warn_img, width="stretch")

    # Auto-Show Prevention Posters (YELLOW / Moderate Risk)
    if result["is_moderate_dengue"] or result["is_moderate_malaria"]:
        st.markdown(f"#### {t['prevent_title']}")
        p1, p2 = st.columns(2)
        if result["is_moderate_dengue"]:
            dp_img = find_image("dengue_preventation.jpg")
            if dp_img:
                with p1:
                    st.image(dp_img, caption="How to Prevent Dengue", width="stretch")
        if result["is_moderate_malaria"]:
            mp_img = find_image("malaria_preventation.jpg")
            if mp_img:
                with p2:
                    st.image(mp_img, caption="How to Prevent Malaria", width="stretch")

    # Nearby Hospitals & Clinics
    loc_str = f"{st.session_state.district}, {st.session_state.city}, {st.session_state.state}"
    st.markdown(f"#### {t['clinic_title'].format(location=loc_str)}")
    st.caption(t["clinic_sub"])

    clinics = CLINIC_DIRECTORY.get(st.session_state.state, [
        ("Nearest Hospital Emergency Department", loc_str, "24h Emergency, Dengue & Malaria"),
        ("Nearest Klinik Kesihatan (KKM)", loc_str, "Dengue NS1, FBC & Malaria BFMP"),
    ])
    for name, addr, service in clinics:
        st.markdown(
            f'<div class="clinic-card">'
            f'<div style="font-weight:700; font-size:15.5px;">🏥 {name}</div>'
            f'<div style="font-size:13.5px; opacity:0.85;">📍 {addr}</div>'
            f'<div style="font-size:13px; color:#0d9488; font-weight:600; margin-top:4px;">✅ {service}</div>'
            f'</div>',
            unsafe_allow_html=True,
        )

    maps_query = urllib.parse.quote(f"Klinik Kesihatan Hospital dengue malaria {loc_str}")
    st.link_button(t["maps_btn"], f"https://www.google.com/maps/search/?api=1&query={maps_query}", width="stretch")

    if result["is_high_risk"]:
        st.markdown(
            f'<div class="help-box"><h4>{t["help_title"]}</h4>{t["help_body"]}</div>',
            unsafe_allow_html=True,
        )

    # Blood Test Snapshot
    if payload["include_labs"]:
        lab_rows = [
            {t["col_item"]: "🩸 White Blood Cells (WBC)", t["col_status"]: classify_wbc(payload["wbc_count"], lang)},
            {t["col_item"]: "🩹 Platelet Count", t["col_status"]: classify_platelet(payload["platelet_count"], lang)},
            {t["col_item"]: "🧪 Blood Thickness (HCT)", t["col_status"]: t["hct_opts"][payload["haematocrit_hct_idx"]]},
            {t["col_item"]: "🦠 Malaria Test (BFMP/RDT)", t["col_status"]: t["malaria_rdt_opts"][payload["malaria_rdt_idx"]]},
        ]
        st.markdown(f"#### {t['summary_header']}")
        st.dataframe(pd.DataFrame(lab_rows), width="stretch", hide_index=True)

    # Show ALL matched rules with H count
    with st.expander(t["rules_expander"].format(count=len(result["fired_rules"]))):
        for r in result["fired_rules"]:
            st.write(f"- {r}")

    st.caption(t["disclaimer"])
    st.markdown("---")
    if st.button(t["start_over"]):
        for k, v in defaults.items():
            if k not in ("lang", "theme"):
                st.session_state[k] = v
        st.session_state.step = 1
        st.rerun()