import streamlit as st
import pandas as pd
import urllib.parse

# Page configuration
st.set_page_config(
    page_title="Dengue Health Checker | Pemeriksa Kesihatan Denggi",
    page_icon="🏥",
    layout="centered",
)

# ==================== SESSION STATE INIT ====================
defaults = {
    "step": 1,
    "lang": "EN",
    "theme": "light",
    # Step 1
    "age": 25,
    "gender": None,
    "state": "-- Select State --",
    "city": "-- Select City --",
    "district": "-- Select District --",
    "area_type": None,
    "ever_dengue": None,
    "household_exp": None,
    "stagnant_water": None,
    # Step 2
    "fever_bool": False,
    "fever_days": 0,
    "max_temperature_c": 37.0,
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
    "early_abdominal": None,
    "early_bleeding": None,
    "early_rash": None,
    "rash_noticed": None,
    "early_chills": None,
    "early_diarrhea": None,
    "include_labs": False,
    "platelet_count": 0,
    "wbc_count": 0,
    "haematocrit_hct_idx": 0,
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

lang = st.session_state.lang
is_dark = st.session_state.theme == "dark"

# ==================== DYNAMIC THEME CSS ====================
if is_dark:
    bg_color = "#0f172a"
    card_bg = "#1e293b"
    text_color = "#f1f5f9"
    muted_text = "#cbd5e1"
    border_color = "#334155"
    accent_bg = "#134e4a"
    info_bg = "#1e3a5f"
    warn_bg = "#451a03"
    help_bg = "#1e293b"
    btn_bg = "#0d9488"
    btn_hover = "#0f766e"
else:
    bg_color = "#f4f8fb"
    card_bg = "#ffffff"
    text_color = "#0f172a"
    muted_text = "#475569"
    border_color = "#e2e8f0"
    accent_bg = "#e6f4f1"
    info_bg = "#eff6ff"
    warn_bg = "#fff7ed"
    help_bg = "#ffffff"
    btn_bg = "#006680"
    btn_hover = "#004c60"

st.markdown(
    f"""
    <style>
    .stApp {{
        background-color: {bg_color};
        color: {text_color};
    }}
    .stApp p, .stApp label, .stApp span, .stApp div {{
        color: {text_color};
    }}
    .hospital-header {{
        background: linear-gradient(135deg, #005b96 0%, #008080 100%);
        color: #ffffff !important;
        padding: 22px 24px;
        border-radius: 14px;
        margin-bottom: 18px;
        box-shadow: 0 6px 16px rgba(0, 91, 150, 0.22);
    }}
    .hospital-header h1, .hospital-header p {{
        color: #ffffff !important;
        margin: 0;
    }}
    .hospital-header h1 {{
        font-size: 26px;
        font-weight: 700;
    }}
    .hospital-header p {{
        margin-top: 6px;
        font-size: 14.5px;
        opacity: 0.95;
    }}
    .step-card {{
        background-color: {card_bg};
        padding: 16px 20px;
        border-left: 6px solid #008080;
        border-radius: 10px;
        margin-bottom: 16px;
        border: 1px solid {border_color};
        border-left: 6px solid #008080;
        box-shadow: 0 2px 8px rgba(0,0,0,0.06);
    }}
    .step-card h3 {{
        margin: 0 0 4px 0;
        font-size: 20px;
    }}
    .step-card p {{
        margin: 0;
        font-size: 14px;
        color: {muted_text};
    }}
    .notice-box {{
        background-color: {info_bg};
        border-left: 5px solid #0284c7;
        padding: 12px 16px;
        border-radius: 8px;
        margin: 10px 0 14px 0;
        font-size: 13.5px;
    }}
    .warn-explain {{
        background-color: {warn_bg};
        border-left: 5px solid #ea580c;
        padding: 10px 14px;
        border-radius: 8px;
        margin: 6px 0 12px 0;
        font-size: 13px;
    }}
    .rash-card {{
        background-color: {card_bg};
        border: 1px solid {border_color};
        border-radius: 10px;
        padding: 12px;
        margin: 8px 0 14px 0;
    }}
    .metric-card {{
        background-color: {card_bg};
        border: 1px solid {border_color};
        border-radius: 12px;
        padding: 14px 16px;
        text-align: center;
        box-shadow: 0 2px 6px rgba(0,0,0,0.05);
        margin-bottom: 10px;
    }}
    .metric-title {{
        font-size: 12.5px;
        color: {muted_text};
        margin-bottom: 4px;
    }}
    .metric-val {{
        font-size: 18px;
        font-weight: 700;
    }}
    .clinic-card {{
        background-color: {card_bg};
        border: 1px solid {border_color};
        border-left: 5px solid #008080;
        border-radius: 10px;
        padding: 14px 18px;
        margin-bottom: 10px;
    }}
    .triage-red {{
        background-color: #fdecea;
        border-left: 7px solid #d32f2f;
        color: #7f1d1d !important;
        padding: 20px;
        border-radius: 12px;
        margin-bottom: 16px;
    }}
    .triage-red * {{ color: #7f1d1d !important; }}
    .triage-orange {{
        background-color: #fff4e5;
        border-left: 7px solid #ed6c02;
        color: #7c2d12 !important;
        padding: 20px;
        border-radius: 12px;
        margin-bottom: 16px;
    }}
    .triage-orange * {{ color: #7c2d12 !important; }}
    .triage-yellow {{
        background-color: #fefce8;
        border-left: 7px solid #eab308;
        color: #713f12 !important;
        padding: 20px;
        border-radius: 12px;
        margin-bottom: 16px;
    }}
    .triage-yellow * {{ color: #713f12 !important; }}
    .triage-green {{
        background-color: #ecfdf5;
        border-left: 7px solid #10b981;
        color: #064e3b !important;
        padding: 20px;
        border-radius: 12px;
        margin-bottom: 16px;
    }}
    .triage-green * {{ color: #064e3b !important; }}
    .help-box {{
        background-color: {help_bg};
        border: 2px solid #d32f2f;
        border-radius: 12px;
        padding: 16px 20px;
        margin-top: 14px;
        margin-bottom: 16px;
    }}
    .toggle-bar {{
        background-color: {card_bg};
        border: 1px solid {border_color};
        border-radius: 12px;
        padding: 10px 14px;
        margin-bottom: 12px;
    }}
    .stButton>button {{
        background-color: {btn_bg};
        color: #ffffff !important;
        font-size: 15px;
        font-weight: 600;
        border-radius: 9px;
        height: 46px;
        width: 100%;
        border: none;
        box-shadow: 0 2px 6px rgba(0,0,0,0.12);
    }}
    .stButton>button:hover {{
        background-color: {btn_hover};
        color: #ffffff !important;
    }}
    </style>
    """,
    unsafe_allow_html=True,
)

# ==================== MALAYSIA LOCATION & CLINIC DIRECTORY ====================
MALAYSIA_LOCATIONS = {
    "W.P. Kuala Lumpur": {
        "Kuala Lumpur": ["Cheras", "Setapak", "Wangsa Maju", "Kepong", "Brickfields", "Bukit Bintang", "Titiwangsa", "Sentul", "Bangsar"],
    },
    "Selangor": {
        "Shah Alam": ["Seksyen 1–13", "Seksyen 14–24", "Setia Alam", "Kota Kemuning", "Bukit Jelutong"],
        "Petaling Jaya": ["SS2", "Kelana Jaya", "Damansara Utama", "Sunway", "Ara Damansara", "PJU"],
        "Subang Jaya": ["USJ", "SS15", "Putra Heights", "Bandar Sunway"],
        "Klang": ["Bandar Klang", "Bukit Tinggi", "Meru", "Kapar", "Pelabuhan Klang"],
        "Kajang": ["Bandar Kajang", "Bangi", "Cheras Selatan", "Semenyih"],
        "Gombak": ["Batu Caves", "Selayang", "Gombak Setia", "Rawang"],
    },
    "W.P. Putrajaya": {
        "Putrajaya": ["Presint 1–6", "Presint 7–11", "Presint 12–16", "Presint 17–20"],
    },
    "Johor": {
        "Johor Bahru": ["Bandaraya JB", "Skudai", "Tampoi", "Permas Jaya", "Pasir Gudang", "Larkin"],
        "Batu Pahat": ["Bandar Penggaram", "Yong Peng", "Parit Raja"],
        "Muar": ["Bandar Maharani", "Tangkak", "Pagoh"],
    },
    "Pulau Pinang": {
        "George Town": ["Jelutong", "Gelugor", "Air Itam", "Tanjung Tokong", "Bayan Lepas"],
        "Seberang Perai": ["Butterworth", "Bukit Mertajam", "Nibong Tebal", "Kepala Batas"],
    },
    "Perak": {
        "Ipoh": ["Bandaraya Ipoh", "Tambun", "Menglembu", "Bercham", "Gunung Rapat"],
        "Taiping": ["Bandar Taiping", "Kamunting", "Simpang"],
        "Seri Iskandar": ["Bota", "Tronoh", "Parit"],
    },
    "Negeri Sembilan": {
        "Seremban": ["Bandar Seremban", "Senawang", "Nilai", "Rasah"],
        "Port Dickson": ["Bandar PD", "Lukut", "Teluk Kemang"],
    },
    "Melaka": {
        "Melaka Tengah": ["Bandaraya Melaka", "Ayer Keroh", "Bukit Baru", "Klebang"],
        "Alor Gajah": ["Bandar Alor Gajah", "Masjid Tanah", "Durian Tunggal"],
    },
    "Kedah": {
        "Alor Setar": ["Bandar Alor Setar", "Anak Bukit", "Kuala Kedah"],
        "Sungai Petani": ["Bandar SP", "Bedong", "Gurun"],
        "Langkawi": ["Kuah", "Padang Matsirat", "Pantai Cenang"],
    },
    "Pahang": {
        "Kuantan": ["Bandar Kuantan", "Indera Mahkota", "Beserah", "Gambang"],
        "Temerloh": ["Bandar Temerloh", "Mentakab"],
    },
    "Terengganu": {
        "Kuala Terengganu": ["Bandar KT", "Batu Buruk", "Gong Badak", "Kuala Nerus"],
        "Kemaman": ["Chukai", "Kerteh", "Paka"],
    },
    "Kelantan": {
        "Kota Bharu": ["Bandar KB", "Kubang Kerian", "Pengkalan Chepa", "Wakaf Bharu"],
        "Pasir Mas": ["Bandar Pasir Mas", "Rantau Panjang"],
    },
    "Perlis": {
        "Kangar": ["Bandar Kangar", "Arau", "Kuala Perlis"],
    },
    "Sabah": {
        "Kota Kinabalu": ["Bandaraya KK", "Likas", "Inanam", "Luyang", "Sepanggar"],
        "Sandakan": ["Bandar Sandakan", "Batu 4–8"],
        "Tawau": ["Bandar Tawau", "Balung"],
    },
    "Sarawak": {
        "Kuching": ["Bandaraya Kuching", "Petra Jaya", "Batu Kawa", "Tabuan Jaya"],
        "Miri": ["Bandar Miri", "Pujut", "Lutong"],
        "Sibu": ["Bandar Sibu", "Selangau"],
    },
}

CLINIC_DIRECTORY = {
    "W.P. Kuala Lumpur": [
        ("Hospital Kuala Lumpur (HKL)", "Jalan Pahang, 50586 Kuala Lumpur", "24h Emergency & Trauma"),
        ("Hospital Canselor Tuanku Muhriz (HCTM / HUKM)", "Cheras, 56000 Kuala Lumpur", "24h Emergency & Dengue Care"),
        ("Klinik Kesihatan Cheras", "Jalan Yaacob Latif, Cheras", "Dengue Rapid Test (NS1) & FBC"),
        ("Klinik Kesihatan Setapak", "Jalan Air Jernih, Setapak", "Dengue Rapid Test (NS1) & FBC"),
    ],
    "Selangor": [
        ("Hospital Shah Alam", "Seksyen 7, 40000 Shah Alam", "24h Emergency & Trauma"),
        ("Hospital Sungai Buloh", "Jalan Hospital, 47000 Sungai Buloh", "Infectious Disease Reference Centre"),
        ("Hospital Tengku Ampuan Rahimah (HTAR)", "Jalan Langat, 41200 Klang", "24h Emergency & Trauma"),
        ("Pusat Perubatan Universiti Malaya (PPUM)", "Lembah Pantai / Petaling Jaya", "24h Emergency & Dengue Care"),
        ("Klinik Kesihatan Kelana Jaya / Seksyen 7 / Kajang", "Nearest KKM Clinic in your district", "Dengue Rapid Test (NS1) & FBC"),
    ],
    "W.P. Putrajaya": [
        ("Hospital Putrajaya", "Presint 7, 62250 Putrajaya", "24h Emergency & Trauma"),
        ("Klinik Kesihatan Presint 9", "Presint 9, Putrajaya", "Dengue Rapid Test (NS1) & FBC"),
        ("Klinik Kesihatan Presint 18", "Presint 18, Putrajaya", "Dengue Rapid Test (NS1) & FBC"),
    ],
    "Johor": [
        ("Hospital Sultanah Aminah (HSA)", "Jalan Persiaran Abu Bakar Sultan, JB", "24h Emergency & Trauma"),
        ("Hospital Sultan Ismail (HSI)", "Jalan Mutiara Emas Utama, JB", "24h Emergency & Dengue Care"),
        ("Hospital Sultanah Nora Ismail", "Batu Pahat", "24h Emergency & Trauma"),
        ("Klinik Kesihatan Mahmoodiah / Tampoi", "Johor Bahru", "Dengue Rapid Test (NS1) & FBC"),
    ],
    "Pulau Pinang": [
        ("Hospital Pulau Pinang (HPP)", "Jalan Residensi, George Town", "24h Emergency & Trauma"),
        ("Hospital Seberang Jaya", "Jalan Tun Hussein Onn, Perai", "24h Emergency & Trauma"),
        ("Klinik Kesihatan Jalan Perak / Bayan Baru", "Penang Island", "Dengue Rapid Test (NS1) & FBC"),
    ],
    "Perak": [
        ("Hospital Raja Permaisuri Bainun (HRPB)", "Jalan Raja Ashman Shah, Ipoh", "24h Emergency & Trauma"),
        ("Hospital Taiping", "Jalan Taming Sari, Taiping", "24h Emergency & Trauma"),
    ],
    "Negeri Sembilan": [
        ("Hospital Tuanku Ja'afar (HTJ)", "Jalan Rasah, Seremban", "24h Emergency & Trauma"),
        ("Hospital Port Dickson", "Port Dickson", "24h Emergency & Trauma"),
    ],
    "Melaka": [
        ("Hospital Melaka", "Jalan Mufti Haji Khalil, Melaka", "24h Emergency & Trauma"),
        ("Hospital Alor Gajah", "Alor Gajah, Melaka", "24h Emergency & Trauma"),
    ],
    "Kedah": [
        ("Hospital Sultanah Bahiyah", "Alor Setar, Kedah", "24h Emergency & Trauma"),
        ("Hospital Sultan Abdul Halim", "Sungai Petani, Kedah", "24h Emergency & Trauma"),
    ],
    "Pahang": [
        ("Hospital Tengku Ampuan Afzan (HTAA)", "Kuantan, Pahang", "24h Emergency & Trauma"),
        ("Hospital Sultan Haji Ahmad Shah", "Temerloh, Pahang", "24h Emergency & Trauma"),
    ],
    "Terengganu": [
        ("Hospital Sultanah Nur Zahirah (HSNZ)", "Kuala Terengganu", "24h Emergency & Trauma"),
        ("Hospital Kemaman", "Chukai, Kemaman", "24h Emergency & Trauma"),
    ],
    "Kelantan": [
        ("Hospital Raja Perempuan Zainab II (HRPZ II)", "Kota Bharu", "24h Emergency & Trauma"),
        ("Hospital Pakar Universiti Sains Malaysia (HPUSM)", "Kubang Kerian", "24h Emergency & Dengue Care"),
    ],
    "Perlis": [
        ("Hospital Tuanku Fauziah (HTF)", "Kangar, Perlis", "24h Emergency & Trauma"),
    ],
    "Sabah": [
        ("Hospital Queen Elizabeth I & II", "Kota Kinabalu", "24h Emergency & Trauma"),
        ("Hospital Duchess of Kent", "Sandakan", "24h Emergency & Trauma"),
        ("Hospital Tawau", "Tawau", "24h Emergency & Trauma"),
    ],
    "Sarawak": [
        ("Hospital Umum Sarawak (HUS)", "Kuching", "24h Emergency & Trauma"),
        ("Hospital Miri", "Miri", "24h Emergency & Trauma"),
        ("Hospital Sibu", "Sibu", "24h Emergency & Trauma"),
    ],
}

# ==================== BILINGUAL DICTIONARY ====================
TEXT = {
    "EN": {
        "title": "🏥 Dengue Health Checker",
        "subtitle": "Quick & friendly self-check to spot dengue early and know when to see a doctor.",
        "notice_top": "ℹ️ <b>Quick Tip:</b> Takes about 2 minutes. Please answer every section carefully so your result is accurate.",
        "step_label": "Step {step} of 4",
        "err_missing": "⚠️ Please complete these fields before continuing: {fields}",
        # Step 1
        "step1_title": "👤 Step 1: About You & Your Area",
        "step1_desc": "Basic info helps us check your risk and suggest nearby clinics.",
        "age": "Age (years) — Enter 0 for babies under 1 year",
        "gender": "Gender",
        "gender_opts": ["Male", "Female"],
        "state": "State (Negeri)",
        "city": "City / Town (Bandar)",
        "district": "District / Area (Daerah / Kawasan)",
        "select_state_ph": "-- Select State --",
        "select_city_ph": "-- Select City --",
        "select_district_ph": "-- Select District --",
        "area_type": "Type of Neighbourhood",
        "area_opts": [
            "Urban (City / High-rise / Town)",
            "Semi-urban (Suburb / Taman Perumahan)",
            "Rural (Village / Kampung)",
        ],
        "ever_dengue": "Have you had dengue before?",
        "household_exp": "Anyone at home or next door had dengue in the last 14 days?",
        "stagnant_water": "Any stagnant water near your home (flower pots, drains, containers)?",
        "yes_no": ["No", "Yes"],
        "yes_no_unk": ["No", "Yes", "Not Sure"],
        "next_step2": "Next: Fever & Pain ➡️",
        # Step 2
        "step2_title": "🌡️ Step 2: Fever & Body Aches",
        "step2_desc": "Tick the box only if you have that symptom. Extra questions will appear automatically.",
        "fever_bool": "🌡️ Do you have a fever or feel hot?",
        "fever_days": "How many days have you had a fever? (Enter 0 if no fever)",
        "max_temp": "Highest Body Temperature in °C (Normal: ~37.0°C | Fever: 38.0°C+)",
        "fever_off_note": "✅ Unchecked: Recorded as <b>No fever</b> (0 days, 37.0°C).",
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
        "general_group": "😫 General Feeling",
        "fatigue": "Extreme tiredness or weakness (Fatigue)",
        "appetite": "Loss of appetite (Not wanting to eat or drink)",
        "chills": "Shivering or feeling cold (Chills)",
        "diarrhea": "Loose watery stools (Diarrhea)",
        "warning_group": "🚨 Important Warning Signs",
        "abdominal": "⚠️ Stomach or tummy pain (Abdominal pain)",
        "abdominal_help": "<b>When to tick Yes:</b> Constant or worsening tummy ache, sharp pain (especially upper right side), or pain when your tummy is gently pressed—not just normal mild hunger pangs.",
        "bleeding": "⚠️ Any bleeding",
        "bleeding_help": "<b>When to tick Yes:</b> Bleeding gums when brushing teeth, sudden nosebleed, tiny flat red/purple spots under the skin, easy bruising, vomiting blood, or black/tarry stool.",
        "rash_group": "🔴 Skin Rash Check",
        "rash": "Skin rash or red patches",
        "rash_noticed": "Doctor or family noticed a dengue-like skin rash",
        "rash_caption": "Example reference: Dengue rash often looks like flat red blotches or tiny red pin-prick dots (petechiae) on the arms, chest, or legs.",
        "lab_header": "🧪 Blood Test Results (Optional)",
        "lab_desc": "Only tick this if you already did a Full Blood Count (FBC) at a clinic.",
        "include_labs": "I have my blood test (FBC) results to enter",
        "platelet": "Platelet Count (/uL) — Normal: 150,000 – 450,000",
        "wbc": "White Blood Cell / WBC (/uL) — Normal: 4,000 – 11,000",
        "hct": "Haematocrit (HCT) Blood Thickness Status",
        "hct_opts": [
            "Normal Baseline (≤40% female, ≤46% male)",
            "Slightly Thick / Moderate Rise (10% – 19% rise)",
            "⚠️ Very Thick Blood / Significant Leakage (≥20% rise)",
        ],
        "run_eval": "🩺 Check My Health Result",
        # Step 4
        "step4_title": "📋 Your Dengue Health Result",
        "triage_label": "What to do next",
        "warning_header": "⚠️ Warning Signs Found:",
        "clinic_title": "🏥 Nearest Hospitals & Clinics for Dengue Check ({location})",
        "clinic_sub": "Recommended facilities near your selected area. Always call ahead or walk into triage and say \"Suspected Dengue\".",
        "maps_btn": "🗺️ Search Nearby Dengue Clinics on Google Maps",
        "help_title": "🚑 Emergency Contacts (Malaysia)",
        "help_body": """
        <ul>
            <li><b>🚨 Emergency Ambulance (24h):</b> Call <b>999</b> right away for bleeding, severe tummy pain, constant vomiting, or drowsiness.</li>
            <li><b>📞 KKM CPRC Dengue Hotline:</b> <b>03-8881 0200 / 03-8881 0600</b></li>
        </ul>
        """,
        "summary_header": "📌 Quick Health Snapshot",
        "col_item": "Health Check Item",
        "col_status": "Your Status",
        "rules_expander": "🔬 View Clinical Rules Matched ({count} rules)",
        "start_over": "🔄 Check Another Person / Start Over",
        "disclaimer": "⚕️ Medical Note: This tool provides educational guidance only and does not replace a doctor's examination or blood test.",
    },
    "MS": {
        "title": "🏥 Pemeriksa Kesihatan Denggi",
        "subtitle": "Semakan mudah & mesra untuk kenal pasti denggi awal dan tahu bila perlu ke doktor.",
        "notice_top": "ℹ️ <b>Tip Ringkas:</b> Mengambil masa ~2 minit. Sila jawab setiap bahagian dengan lengkap untuk keputusan tepat.",
        "step_label": "Langkah {step} daripada 4",
        "err_missing": "⚠️ Sila lengkapkan ruangan ini sebelum teruskan: {fields}",
        # Step 1
        "step1_title": "👤 Langkah 1: Maklumat Anda & Kawasan",
        "step1_desc": "Maklumat asas membantu menilai risiko & cadangkan klinik terdekat.",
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
        "household_exp": "Ada ahli rumah atau jiran kena denggi dalam 14 hari lepas?",
        "stagnant_water": "Ada air bertakung dekat rumah (pasu, longkang, bekas terbiar)?",
        "yes_no": ["Tidak", "Ya"],
        "yes_no_unk": ["Tidak", "Ya", "Tidak Pasti"],
        "next_step2": "Seterusnya: Demam & Sakit Badan ➡️",
        # Step 2
        "step2_title": "🌡️ Langkah 2: Demam & Sakit Badan",
        "step2_desc": "Tandakan kotak jika anda alami gejala tersebut. Soalan tambahan akan muncul automatik.",
        "fever_bool": "🌡️ Adakah anda demam atau badan terasa panas?",
        "fever_days": "Sudah berapa hari demam? (Masukkan 0 jika tiada demam)",
        "max_temp": "Suhu Badan Tertinggi dalam °C (Normal: ~37.0°C | Demam: 38.0°C+)",
        "fever_off_note": "✅ Tidak ditanda: Direkodkan sebagai <b>Tiada demam</b> (0 hari, 37.0°C).",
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
        "nausea": "Rasa loya atau mual (Nausea)",
        "vomit_bool": "Adakah anda muntah-muntah?",
        "vomit_day": "Berapa kali anda muntah dalam 24 jam lepas?",
        "general_group": "😫 Keadaan Umum",
        "fatigue": "Terlalu letih atau tidak bermaya (Fatigue)",
        "appetite": "Hilang selera makan atau minum",
        "chills": "Menggigil atau rasa sejuk (Chills)",
        "diarrhea": "Cirit-birit / najis cair",
        "warning_group": "🚨 Tanda Amaran Penting",
        "abdominal": "⚠️ Sakit perut atau memulas (Abdominal pain)",
        "abdominal_help": "<b>Bila perlu tanda Ya:</b> Sakit perut berterusan atau makin teruk, sakit mencucuk (terutama bahagian kanan atas), atau sakit bila perut ditekan perlahan—bukan sekadar lapar biasa.",
        "bleeding": "⚠️ Sebarang pendarahan",
        "bleeding_help": "<b>Bila perlu tanda Ya:</b> Gusi berdarah masa gosok gigi, hidung berdarah tiba-tiba, bintik merah/ungu halus bawah kulit, mudah lebam, muntah darah, atau najis hitam pekat.",
        "rash_group": "🔴 Pemeriksaan Ruam Kulit",
        "rash": "Ruam kulit atau tompok merah",
        "rash_noticed": "Doktor atau keluarga perasan ruam denggi pada kulit",
        "rash_caption": "Rujukan contoh: Ruam denggi biasanya kelihatan seperti tompok merah rata atau bintik merah halus pada tangan, dada, atau kaki.",
        "lab_header": "🧪 Keputusan Ujian Darah (Pilihan)",
        "lab_desc": "Tandakan jika anda sudah buat ujian darah (FBC) di klinik.",
        "include_labs": "Saya ada keputusan ujian darah (FBC) untuk dimasukkan",
        "platelet": "Bacaan Platelet (/uL) — Normal: 150,000 – 450,000",
        "wbc": "Sel Darah Putih / WBC (/uL) — Normal: 4,000 – 11,000",
        "hct": "Status Kepekatan Darah / Haematocrit (HCT)",
        "hct_opts": [
            "Paras Normal (≤40% wanita, ≤46% lelaki)",
            "Sedikit Pekat / Peningkatan Sederhana (naik 10% – 19%)",
            "⚠️ Darah Sangat Pekat / Kebocoran Ketara (naik ≥20%)",
        ],
        "run_eval": "🩺 Semak Keputusan Kesihatan Saya",
        # Step 4
        "step4_title": "📋 Keputusan Saringan Denggi Anda",
        "triage_label": "Langkah seterusnya",
        "warning_header": "⚠️ Tanda Amaran Dikesan:",
        "clinic_title": "🏥 Hospital & Klinik Terdekat Untuk Pemeriksaan Denggi ({location})",
        "clinic_sub": "Kemudahan disyorkan berhampiran kawasan anda. Maklumkan jururawat saringan: \"Disyaki Denggi\".",
        "maps_btn": "🗺️ Cari Klinik Denggi Terdekat di Google Maps",
        "help_title": "🚑 Talian Kecemasan (Malaysia)",
        "help_body": """
        <ul>
            <li><b>🚨 Ambulans Kecemasan (24 Jam):</b> Hubungi <b>999</b> segera jika ada pendarahan, sakit perut teruk, muntah berterusan, atau mengantuk/lemah.</li>
            <li><b>📞 Talian CPRC Denggi KKM:</b> <b>03-8881 0200 / 03-8881 0600</b></li>
        </ul>
        """,
        "summary_header": "📌 Ringkasan Kesihatan Anda",
        "col_item": "Perkara Diperiksa",
        "col_status": "Status Anda",
        "rules_expander": "🔬 Lihat Peraturan Klinikal Sepadan ({count} peraturan)",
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

def classify_fever_phase(days: int, lang: str) -> str:
    if days == 0:
        return "0 days" if lang == "EN" else "0 hari"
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

# ==================== EVALUATION ENGINE ====================
def evaluate_heuristics_and_triage(data: dict, lang: str) -> dict:
    fired_rules = []
    notes = []

    early_nausea = data["early_nausea"] == "Yes"
    early_fatigue = data["early_fatigue"] == "Yes"
    early_appetite_loss = data["early_appetite_loss"] == "Yes"
    early_abdominal_pain = data["early_abdominal_pain"] == "Yes"
    early_bleeding = data["early_bleeding"] == "Yes"
    early_rash = data["early_rash"] == "Yes"
    rash_bool = early_rash or (data["rash_noticed"] == "Yes")

    household_exp = data["household_dengue_exposure_14d"] == "Yes"
    stagnant_water = data["stagnant_water"]

    fever_days = data["fever_days"]
    max_temp_c = data["max_temperature_c"]
    fever_bool = data["fever_bool"]

    headache_sev = data["headache_severity"]
    headache_bool = data["headache_bool"] or (headache_sev >= 4)

    retro_orbital = data["retro_orbital_pain"]
    muscle_pain = data["muscle_pain"]
    joint_pain = data["joint_pain"]
    muscle_bool = data["muscle_pain_bool"] or (muscle_pain >= 1)
    joint_bool = joint_pain >= 1

    vomiting_per_day = data["vomiting_per_day"]
    vomiting_bool = data["vomiting_bool"] and (vomiting_per_day > 0)

    has_labs = data["include_labs"]
    platelet = data["platelet_count"]
    wbc = data["wbc_count"]
    hct_idx = data["haematocrit_hct_idx"]

    # Rules H1 - H30
    if early_nausea and early_fatigue and early_appetite_loss:
        fired_rules.append("H1: Nausea + Fatigue + Appetite Loss -> Flag pattern for dengue assessment.")
    if early_nausea and early_appetite_loss:
        fired_rules.append("H2: Nausea + Appetite Loss -> Consider both symptoms.")
    if early_nausea and early_fatigue:
        fired_rules.append("H3: Nausea + Fatigue -> Identify combination.")
    if household_exp and stagnant_water == "Yes":
        fired_rules.append("H4: Household Dengue Exposure + Stagnant Water -> Environmental risk identified.")
    if early_nausea and early_abdominal_pain:
        fired_rules.append("H5: Nausea + Abdominal Pain -> Flag for further assessment.")
    if fever_days > 0 and max_temp_c >= 38.0:
        fired_rules.append("H6: Fever Days > 0 & High Temp recorded -> Include fever severity.")
    if headache_sev > 0 and muscle_pain > 0 and joint_pain > 0:
        fired_rules.append("H7: Headache + Muscle + Joint Pain recorded.")
    if fever_bool and headache_bool and muscle_bool:
        fired_rules.append("H8: Fever + Headache + Muscle Pain -> Classic dengue triad.")
    if fever_bool and headache_bool:
        fired_rules.append("H9: Fever + Headache -> Associated with dengue assessment.")
    if fever_bool and muscle_bool:
        fired_rules.append("H10: Fever + Muscle Pain -> Flag for clinical check.")
    if headache_bool and muscle_bool:
        fired_rules.append("H11: Headache + Muscle Pain -> Pain pattern identified.")
    if rash_bool and vomiting_bool:
        fired_rules.append("H12: Rash + Vomiting -> Flag symptom combination.")
    if has_labs and platelet > 0 and wbc > 0:
        fired_rules.append("H13: Platelet & WBC provided -> Included in clinical assessment.")
    if fever_days > 0 and fever_bool:
        fired_rules.append("H14: Active Fever Duration recorded.")
    if household_exp:
        fired_rules.append("H15: Household Exposure (14d) -> Relevant risk factor.")
    if stagnant_water == "Yes":
        fired_rules.append("H16: Stagnant Water -> Possible mosquito breeding site.")
    if fever_bool and rash_bool:
        fired_rules.append("H17: Fever + Rash combination.")
    if fever_bool and vomiting_bool:
        fired_rules.append("H18: Fever + Vomiting combination.")
    if not fever_bool and not headache_bool:
        fired_rules.append("H19: No Fever & No Headache recorded.")
    if not rash_bool and not vomiting_bool:
        fired_rules.append("H20: No Rash & No Vomiting recorded.")

    # Warning signs
    persistent_vomiting = vomiting_bool and vomiting_per_day >= 3
    warning_signs = []
    if persistent_vomiting:
        warning_signs.append(f"Frequent Vomiting ({vomiting_per_day}x/day)" if lang == "EN" else f"Muntah Kerap ({vomiting_per_day}x/hari)")
    if early_abdominal_pain:
        warning_signs.append("Stomach / Tummy Pain" if lang == "EN" else "Sakit Perut")
    if early_bleeding:
        warning_signs.append("Bleeding Signs" if lang == "EN" else "Tanda Pendarahan")
    if has_labs and platelet > 0 and platelet <= 100000:
        warning_signs.append(f"Low Platelets ({platelet:,} /uL)" if lang == "EN" else f"Platelet Rendah ({platelet:,} /uL)")
    if has_labs and hct_idx == 2:
        warning_signs.append("Very Thick Blood (HCT ≥20%)" if lang == "EN" else "Darah Pekat (HCT ≥20%)")

    high_risk_age = data["age"] < 1 or data["age"] > 60
    if high_risk_age:
        notes.append(
            "Babies under 1 year and seniors over 60 need closer doctor supervision."
            if lang == "EN"
            else "Bayi bawah 1 tahun dan warga emas melebihi 60 tahun perlukan pemantauan doktor lebih rapi."
        )

    severe_lab_or_bleed = early_bleeding or (has_labs and ((platelet > 0 and platelet < 50000) or hct_idx == 2))
    is_high_risk = False

    if severe_lab_or_bleed:
        is_high_risk = True
        color_class = "triage-red"
        if lang == "EN":
            diagnosis = "🚨 HIGH RISK: Possible Severe Dengue"
            triage = "Go to Hospital Emergency Department Now (Red/Yellow Zone)"
            advice = "You have serious warning signs (bleeding, very low platelets, or very thick blood). Do NOT wait at home. Go to the nearest Hospital Emergency Department right away or call 999."
        else:
            diagnosis = "🚨 RISIKO TINGGI: Kemungkinan Denggi Teruk"
            triage = "Segera ke Jabatan Kecemasan Hospital (Zon Merah/Kuning)"
            advice = "Anda mempunyai tanda amaran serius. JANGAN tunggu di rumah. Terus ke Jabatan Kecemasan Hospital terdekat sekarang atau hubungi 999."
    elif len(warning_signs) > 0 or high_risk_age:
        is_high_risk = True
        color_class = "triage-orange"
        if lang == "EN":
            diagnosis = "⚠️ MODERATE-HIGH RISK: Warning Signs Present"
            triage = "See a Doctor Today at Hospital or Klinik Kesihatan"
            advice = "Because of your warning signs or age group, a doctor should examine you today and monitor your blood count closely."
        else:
            diagnosis = "⚠️ RISIKO SEDERHANA-TINGGI: Ada Tanda Amaran"
            triage = "Jumpa Doktor Hari Ini di Hospital / Klinik Kesihatan"
            advice = "Disebabkan tanda amaran atau faktor umur, doktor perlu memeriksa anda hari ini dan memantau ujian darah anda secara berkala."
    else:
        positive_indicators = sum([
            fever_bool, headache_bool, muscle_bool, joint_bool, retro_orbital >= 4,
            rash_bool, early_nausea, early_fatigue, early_appetite_loss,
            household_exp, stagnant_water == "Yes",
        ])
        if positive_indicators >= 3 or (fever_bool and (headache_bool or muscle_bool or retro_orbital >= 4)):
            color_class = "triage-yellow"
            if lang == "EN":
                diagnosis = "🟡 PROBABLE DENGUE (No Danger Signs Yet)"
                triage = "Visit Klinik Kesihatan / Clinic for a Dengue Blood Test"
                advice = "Your symptoms look like typical dengue. Drink plenty of water/ORS, rest well, get tested at a clinic, and watch closely for danger signs—especially on Days 4 to 7."
            else:
                diagnosis = "🟡 KEMUNGKINAN DENGGI (Tiada Tanda Bahaya)"
                triage = "Ke Klinik Kesihatan / Klinik untuk Ujian Darah Denggi"
                advice = "Gejala anda menyerupai denggi biasa. Minum banyak air/ORS, rehat secukupnya, buat ujian darah di klinik, dan pantau tanda bahaya terutama pada Hari ke-4 hingga ke-7."
        else:
            color_class = "triage-green"
            if lang == "EN":
                diagnosis = "🟢 LOW DENGUE RISK"
                triage = "Home Care, Rest & Fluids"
                advice = "Your current symptoms show a low chance of dengue. Rest at home, stay hydrated, and see a doctor if a high fever or new symptoms appear."
            else:
                diagnosis = "🟢 RISIKO DENGGI RENDAH"
                triage = "Penjagaan di Rumah, Rehat & Minum Air"
                advice = "Gejala semasa menunjukkan risiko denggi rendah. Berehat di rumah, minum air secukupnya, dan jumpa doktor jika demam tinggi atau gejala baru muncul."

    return {
        "diagnosis": diagnosis,
        "triage": triage,
        "advice": advice,
        "warning_signs": warning_signs,
        "notes": notes,
        "fired_rules": fired_rules,
        "color_class": color_class,
        "is_high_risk": is_high_risk,
    }


# ==================== TOP CONTROL BAR (LANGUAGE + THEME) ====================
st.markdown('<div class="toggle-bar">', unsafe_allow_html=True)
bar1, bar2, bar3 = st.columns([2.2, 1.4, 1.4])
with bar1:
    st.markdown(
        f"**{'Language & Theme' if lang == 'EN' else 'Bahasa & Tema'}:** "
        f"{'🇬🇧 EN' if lang == 'EN' else '🇲🇾 BM'} · "
        f"{'🌙 Dark' if is_dark else '☀️ Light'}"
    )
with bar2:
    if lang == "EN":
        if st.button("🇲🇾 Tukar ke Bahasa Melayu"):
            st.session_state.lang = "MS"
            st.rerun()
    else:
        if st.button("🇬🇧 Switch to English"):
            st.session_state.lang = "EN"
            st.rerun()
with bar3:
    if is_dark:
        if st.button("☀️ Light Mode"):
            st.session_state.theme = "light"
            st.rerun()
    else:
        if st.button("🌙 Dark Mode"):
            st.session_state.theme = "dark"
            st.rerun()
st.markdown("</div>", unsafe_allow_html=True)

# Header
st.markdown(
    f"""
    <div class="hospital-header">
        <h1>{t['title']}</h1>
        <p>{t['subtitle']}</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(f"<div class='notice-box'>{t['notice_top']}</div>", unsafe_allow_html=True)

# Progress
progress_val = min(st.session_state.step, 4) / 4.0
st.progress(progress_val)
st.write(f"**{t['step_label'].format(step=min(st.session_state.step, 4))}**")


# ==================== STEP 1: DEMOGRAPHICS & LOCATION ====================
if st.session_state.step == 1:
    st.markdown(f"<div class='step-card'><h3>{t['step1_title']}</h3><p>{t['step1_desc']}</p></div>", unsafe_allow_html=True)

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
    # Cascading State -> City -> District dropdowns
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
        format_func=lambda i: "-- Select --" if i is None and lang == "EN" else ("-- Pilih --" if i is None else t["area_opts"][i]),
        index=0 if st.session_state.area_type is None else st.session_state.area_type + 1,
    )

    st.markdown("---")
    ever_dengue = st.radio(
        t["ever_dengue"],
        options=[0, 1],
        format_func=lambda i: t["yes_no"][i],
        index=st.session_state.ever_dengue,
        horizontal=True,
    )
    household_exp = st.radio(
        t["household_exp"],
        options=[0, 1],
        format_func=lambda i: t["yes_no"][i],
        index=st.session_state.household_exp,
        horizontal=True,
    )
    stagnant_water = st.radio(
        t["stagnant_water"],
        options=[0, 1, 2],
        format_func=lambda i: t["yes_no_unk"][i],
        index=st.session_state.stagnant_water,
        horizontal=True,
    )

    # Save state
    st.session_state.age = age
    st.session_state.gender = gender
    st.session_state.state = selected_state
    st.session_state.city = selected_city
    st.session_state.district = selected_district
    st.session_state.area_type = area_type
    st.session_state.ever_dengue = ever_dengue
    st.session_state.household_exp = household_exp
    st.session_state.stagnant_water = stagnant_water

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
        if household_exp is None:
            missing.append(t["household_exp"])
        if stagnant_water is None:
            missing.append(t["stagnant_water"])

        if missing:
            st.error(t["err_missing"].format(fields=", ".join(missing)))
        else:
            st.session_state.step = 2
            st.rerun()


# ==================== STEP 2: FEVER & PAIN SYMPTOMS ====================
elif st.session_state.step == 2:
    st.markdown(f"<div class='step-card'><h3>{t['step2_title']}</h3><p>{t['step2_desc']}</p></div>", unsafe_allow_html=True)

    # Fever section (Conditional show/hide)
    fever_bool = st.checkbox(t["fever_bool"], value=st.session_state.fever_bool)
    if fever_bool:
        fc1, fc2 = st.columns(2)
        with fc1:
            fever_days = st.number_input(t["fever_days"], min_value=0, max_value=30, value=st.session_state.fever_days)
        with fc2:
            max_temperature_c = st.number_input(
                t["max_temp"], min_value=35.0, max_value=45.0, step=0.1, value=float(st.session_state.max_temperature_c)
            )
    else:
        fever_days = 0
        max_temperature_c = 37.0
        st.markdown(f"<div class='notice-box'>{t['fever_off_note']}</div>", unsafe_allow_html=True)

    st.markdown("---")
    # Headache section (Conditional show/hide)
    headache_bool = st.checkbox(t["headache_bool"], value=st.session_state.headache_bool)
    if headache_bool:
        headache_severity = st.slider(t["headache_sev"], min_value=0, max_value=10, value=st.session_state.headache_severity)
        retro_orbital_pain = st.slider(t["retro_pain"], min_value=0, max_value=10, value=st.session_state.retro_orbital_pain)
    else:
        headache_severity = 0
        retro_orbital_pain = 0

    st.markdown("---")
    # Muscle / Body pain section (Conditional show/hide)
    muscle_pain_bool = st.checkbox(t["muscle_bool"], value=st.session_state.muscle_pain_bool)
    if muscle_pain_bool:
        muscle_pain = st.slider(t["muscle_sev"], min_value=0, max_value=10, value=st.session_state.muscle_pain)
        joint_pain = st.slider(t["joint_sev"], min_value=0, max_value=10, value=st.session_state.joint_pain)
    else:
        muscle_pain = 0
        joint_pain = 0

    st.session_state.fever_bool = fever_bool
    st.session_state.fever_days = fever_days
    st.session_state.max_temperature_c = max_temperature_c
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
            st.session_state.step = 3
            st.rerun()


# ==================== STEP 3: OTHER SYMPTOMS & BLOOD TEST ====================
elif st.session_state.step == 3:
    st.markdown(f"<div class='step-card'><h3>{t['step3_title']}</h3><p>{t['step3_desc']}</p></div>", unsafe_allow_html=True)

    # Nausea & Vomiting grouped together
    st.markdown(f"#### {t['stomach_group']}")
    sc1, sc2 = st.columns(2)
    with sc1:
        early_nausea = st.radio(
            t["nausea"],
            options=[0, 1],
            format_func=lambda i: t["yes_no"][i],
            index=st.session_state.early_nausea,
            horizontal=True,
        )
    with sc2:
        vomiting_bool = st.checkbox(t["vomit_bool"], value=st.session_state.vomiting_bool)
        if vomiting_bool:
            vomiting_per_day = st.number_input(
                t["vomit_day"], min_value=1, max_value=30, value=max(1, st.session_state.vomiting_per_day)
            )
        else:
            vomiting_per_day = 0

    st.markdown("---")
    st.markdown(f"#### {t['general_group']}")
    gc1, gc2 = st.columns(2)
    with gc1:
        early_fatigue = st.radio(t["fatigue"], [0, 1], format_func=lambda i: t["yes_no"][i], index=st.session_state.early_fatigue, horizontal=True)
        early_chills = st.radio(t["chills"], [0, 1], format_func=lambda i: t["yes_no"][i], index=st.session_state.early_chills, horizontal=True)
    with gc2:
        early_appetite = st.radio(t["appetite"], [0, 1], format_func=lambda i: t["yes_no"][i], index=st.session_state.early_appetite, horizontal=True)
        early_diarrhea = st.radio(t["diarrhea"], [0, 1], format_func=lambda i: t["yes_no"][i], index=st.session_state.early_diarrhea, horizontal=True)

    st.markdown("---")
    # Warning signs with clear explanations
    st.markdown(f"#### {t['warning_group']}")
    early_abdominal = st.radio(t["abdominal"], [0, 1], format_func=lambda i: t["yes_no"][i], index=st.session_state.early_abdominal, horizontal=True)
    st.markdown(f"<div class='warn-explain'>{t['abdominal_help']}</div>", unsafe_allow_html=True)

    early_bleeding = st.radio(t["bleeding"], [0, 1], format_func=lambda i: t["yes_no"][i], index=st.session_state.early_bleeding, horizontal=True)
    st.markdown(f"<div class='warn-explain'>{t['bleeding_help']}</div>", unsafe_allow_html=True)

    st.markdown("---")
    # Rash section with visual example + clearly visible required choice
    st.markdown(f"#### {t['rash_group']}")
    rc1, rc2 = st.columns([1.2, 1])
    with rc1:
        early_rash = st.radio(t["rash"], [0, 1], format_func=lambda i: t["yes_no"][i], index=st.session_state.early_rash, horizontal=True)
        rash_noticed = st.radio(t["rash_noticed"], [0, 1], format_func=lambda i: t["yes_no"][i], index=st.session_state.rash_noticed, horizontal=True)
    with rc2:
        st.markdown("<div class='rash-card'>", unsafe_allow_html=True)
        st.image(
            "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3e/Dengue_rash.jpg/400px-Dengue_rash.jpg",
            caption=t["rash_caption"],
            use_container_width=True,
        )
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("---")
    # Optional Blood Test Section
    st.markdown(f"#### {t['lab_header']}")
    st.caption(t["lab_desc"])
    include_labs = st.checkbox(t["include_labs"], value=st.session_state.include_labs)

    platelet_count = st.session_state.platelet_count
    wbc_count = st.session_state.wbc_count
    haematocrit_hct_idx = st.session_state.haematocrit_hct_idx

    if include_labs:
        lc1, lc2 = st.columns(2)
        with lc1:
            platelet_count = st.number_input(t["platelet"], min_value=0, max_value=1000000, step=5000, value=platelet_count)
        with lc2:
            wbc_count = st.number_input(t["wbc"], min_value=0, max_value=50000, step=500, value=wbc_count)
        haematocrit_hct_idx = st.selectbox(
            t["hct"], options=[0, 1, 2], format_func=lambda i: t["hct_opts"][i], index=haematocrit_hct_idx
        )

    # Save Step 3 state
    st.session_state.early_nausea = early_nausea
    st.session_state.vomiting_bool = vomiting_bool
    st.session_state.vomiting_per_day = vomiting_per_day
    st.session_state.early_fatigue = early_fatigue
    st.session_state.early_appetite = early_appetite
    st.session_state.early_chills = early_chills
    st.session_state.early_diarrhea = early_diarrhea
    st.session_state.early_abdominal = early_abdominal
    st.session_state.early_bleeding = early_bleeding
    st.session_state.early_rash = early_rash
    st.session_state.rash_noticed = rash_noticed
    st.session_state.include_labs = include_labs
    st.session_state.platelet_count = platelet_count
    st.session_state.wbc_count = wbc_count
    st.session_state.haematocrit_hct_idx = haematocrit_hct_idx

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
            if early_chills is None:
                missing.append(t["chills"])
            if early_diarrhea is None:
                missing.append(t["diarrhea"])
            if early_abdominal is None:
                missing.append(t["abdominal"])
            if early_bleeding is None:
                missing.append(t["bleeding"])
            if early_rash is None:
                missing.append(t["rash"])
            if rash_noticed is None:
                missing.append(t["rash_noticed"])

            if missing:
                st.error(t["err_missing"].format(fields=", ".join(missing)))
            else:
                st.session_state.step = 4
                st.rerun()


# ==================== STEP 4: VISUAL RESULTS & NEARBY CLINICS ====================
elif st.session_state.step == 4:
    st.subheader(t["step4_title"])

    yn_map = ["No", "Yes"]
    ynu_map = ["No", "Yes", "Unknown"]

    payload = {
        "age": st.session_state.age,
        "household_dengue_exposure_14d": yn_map[st.session_state.household_exp],
        "stagnant_water": ynu_map[st.session_state.stagnant_water],
        "fever_bool": st.session_state.fever_bool,
        "fever_days": st.session_state.fever_days,
        "max_temperature_c": st.session_state.max_temperature_c,
        "headache_bool": st.session_state.headache_bool,
        "headache_severity": st.session_state.headache_severity,
        "retro_orbital_pain": st.session_state.retro_orbital_pain,
        "muscle_pain_bool": st.session_state.muscle_pain_bool,
        "muscle_pain": st.session_state.muscle_pain,
        "joint_pain": st.session_state.joint_pain,
        "early_nausea": yn_map[st.session_state.early_nausea],
        "early_fatigue": yn_map[st.session_state.early_fatigue],
        "early_appetite_loss": yn_map[st.session_state.early_appetite],
        "early_abdominal_pain": yn_map[st.session_state.early_abdominal],
        "early_bleeding": yn_map[st.session_state.early_bleeding],
        "early_rash": yn_map[st.session_state.early_rash],
        "rash_noticed": yn_map[st.session_state.rash_noticed],
        "vomiting_bool": st.session_state.vomiting_bool,
        "vomiting_per_day": st.session_state.vomiting_per_day,
        "include_labs": st.session_state.include_labs,
        "platelet_count": st.session_state.platelet_count,
        "wbc_count": st.session_state.wbc_count,
        "haematocrit_hct_idx": st.session_state.haematocrit_hct_idx,
    }

    result = evaluate_heuristics_and_triage(payload, lang)

    # Triage Hero Card
    st.markdown(
        f"""
        <div class="{result['color_class']}">
            <h2 style="margin-top:0; margin-bottom:8px;">{result['diagnosis']}</h2>
            <p style="font-size:16px; font-weight:700; margin-bottom:8px;">🩺 {t['triage_label']}: {result['triage']}</p>
            <p style="font-size:15px; margin-bottom:0;">{result['advice']}</p>
        </div>
        """,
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
            f"<div class='metric-card'><div class='metric-title'>👤 {'Age Group' if lang=='EN' else 'Kumpulan Umur'}</div>"
            f"<div class='metric-val'>{classify_age_group(payload['age'], lang)}</div></div>",
            unsafe_allow_html=True,
        )
    with m2:
        st.markdown(
            f"<div class='metric-card'><div class='metric-title'>🌡️ {'Fever Status' if lang=='EN' else 'Status Demam'}</div>"
            f"<div class='metric-val'>{classify_fever_status(payload['max_temperature_c'], payload['fever_bool'], lang)}</div></div>",
            unsafe_allow_html=True,
        )
    with m3:
        st.markdown(
            f"<div class='metric-card'><div class='metric-title'>📅 {'Fever Phase' if lang=='EN' else 'Fasa Demam'}</div>"
            f"<div class='metric-val'>{classify_fever_phase(payload['fever_days'], lang)}</div></div>",
            unsafe_allow_html=True,
        )

    # Nearby Hospitals & Clinics based on State, City & District
    loc_str = f"{st.session_state.district}, {st.session_state.city}, {st.session_state.state}"
    st.markdown(f"#### {t['clinic_title'].format(location=loc_str)}")
    st.caption(t["clinic_sub"])

    clinics = CLINIC_DIRECTORY.get(st.session_state.state, [
        ("Nearest Hospital Emergency Department", loc_str, "24h Emergency & Trauma"),
        ("Nearest Klinik Kesihatan (KKM)", loc_str, "Dengue Rapid Test (NS1) & FBC"),
    ])
    for name, addr, service in clinics:
        st.markdown(
            f"""
            <div class="clinic-card">
                <div style="font-weight:700; font-size:15.5px;">🏥 {name}</div>
                <div style="font-size:13.5px; opacity:0.85;">📍 {addr}</div>
                <div style="font-size:13px; color:#0d9488; font-weight:600; margin-top:4px;">✅ {service}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    maps_query = urllib.parse.quote(f"Klinik Kesihatan Hospital dengue {loc_str}")
    st.link_button(t["maps_btn"], f"https://www.google.com/maps/search/?api=1&query={maps_query}", use_container_width=True)

    # Emergency Help Box for High Risk
    if result["is_high_risk"]:
        st.markdown(
            f"""
            <div class="help-box">
                <h4 style="color:#d32f2f; margin-top:0;">{t['help_title']}</h4>
                {t['help_body']}
            </div>
            """,
            unsafe_allow_html=True,
        )

    # Lab Summary Table (if entered)
    if payload["include_labs"]:
        lab_rows = [
            {t["col_item"]: "🩸 White Blood Cells (WBC)", t["col_status"]: classify_wbc(payload["wbc_count"], lang)},
            {t["col_item"]: "🩹 Platelet Count", t["col_status"]: classify_platelet(payload["platelet_count"], lang)},
            {t["col_item"]: "🧪 Blood Thickness (HCT)", t["col_status"]: t["hct_opts"][payload["haematocrit_hct_idx"]]},
        ]
        st.markdown(f"#### {t['summary_header']}")
        st.dataframe(pd.DataFrame(lab_rows), use_container_width=True, hide_index=True)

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