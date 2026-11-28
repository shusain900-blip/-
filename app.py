import streamlit as st

# محول العملات - مشروع مادة التقن
# أسعار تقريبية ثابتة للتعلم، وليست أسعار سوق مباشرة.
# العملة الأساسية في الحساب هي الدينار البحريني.

RATES = {
    "BHD": 1.00,   # دينار بحريني
    "SAR": 9.95,   # ريال سعودي
    "AED": 9.73,   # درهم إماراتي
    "KWD": 0.82,   # دينار كويتي
    "USD": 2.65,   # دولار أمريكي
    "EUR": 2.45,   # يورو
    "GBP": 2.10,   # جنيه إسترليني
    "QAR": 9.65,   # ريال قطري
    "OMR": 1.02,   # ريال عماني
    "EGP": 129.00, # جنيه مصري
}

CURRENCY_NAMES = {
    "BHD": "الدينار البحريني",
    "SAR": "الريال السعودي",
    "AED": "الدرهم الإماراتي",
    "KWD": "الدينار الكويتي",
    "USD": "الدولار الأمريكي",
    "EUR": "اليورو",
    "GBP": "الجنيه الإسترليني",
    "QAR": "الريال القطري",
    "OMR": "الريال العماني",
    "EGP": "الجنيه المصري",
}

SYMBOLS = {
    "BHD": "د.ب",
    "SAR": "ر.س",
    "AED": "د.إ",
    "KWD": "د.ك",
    "USD": "$",
    "EUR": "€",
    "GBP": "£",
    "QAR": "ر.ق",
    "OMR": "ر.ع",
    "EGP": "ج.م",
}

st.set_page_config(page_title="تحويل العملات", page_icon="💗", layout="centered")

st.markdown("""
<style>
    .stApp { background: linear-gradient(180deg, #ffe6f0 0%, #fff5fa 100%); }
    [data-testid="stAppViewContainer"] { direction: rtl; }
    .block-container { max-width: 720px; padding-top: 2rem; }
    h1, h2, h3, p, label, div { text-align: right; }
    .main-title {
        color: #b83272; text-align: center !important;
        font-size: 2.35rem; font-weight: 900; margin-bottom: .3rem;
    }
    .intro {
        color: #914267; text-align: center !important;
        font-size: 1.1rem; line-height: 1.8; margin-bottom: 1.3rem;
    }
    .rate-note {
        text-align: center !important; color: #8f3d68;
        background: #fff0f7; border-radius: 15px; padding: .7rem;
        font-weight: 700; margin-bottom: 1rem;
    }
    [data-testid="stVerticalBlockBorderWrapper"] {
        background: #ffffff; border: 2px solid #f7c1dc !important;
        border-radius: 28px !important; box-shadow: 0 10px 25px #e8a9c7;
        padding: 1rem 1.2rem;
    }
    div[data-testid="stSelectbox"] label,
    div[data-testid="stNumberInput"] label {
        color: #783254; font-weight: 800; font-size: 1rem;
    }
    div[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
        border-radius: 14px; border-color: #e6a5c8;
    }
    div[data-testid="stNumberInput"] input {
        border-radius: 14px; border-color: #e6a5c8;
    }
    .stButton button {
        background: #ed91c1; color: #ffffff; border: 0;
        border-radius: 25px; font-weight: 900; min-height: 3.1rem;
        width: 100%; font-size: 1.05rem;
    }
    .stButton button:hover { background: #d96ba8; color: white; border: 0; }
    .result-box {
        background: #fff0f7; border: 2px solid #efabd0;
        color: #8d2f62; border-radius: 18px; padding: 1.1rem;
        text-align: center !important; font-size: 1.35rem;
        font-weight: 900; margin-top: .6rem;
    }
    .small-note { color: #995477; text-align: center !important; font-size: .85rem; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">💗 تحويل العملات 💗</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="intro">أهلاً بك في محول العملات!<br>'
    'اختاري العملة، أدخلي المبلغ، ثم اضغطي على زر التحويل.</div>',
    unsafe_allow_html=True
)

currency_codes = list(RATES.keys())
currency_options = [f"{code} — {CURRENCY_NAMES[code]}" for code in currency_codes]
option_to_code = dict(zip(currency_options, currency_codes))

with st.container(border=True):
    st.markdown('<div class="rate-note">💱 أسعار تقريبية لغرض المشروع المدرسي</div>', unsafe_allow_html=True)
    from_currency = st.selectbox("العملة المراد التحويل منها", currency_options, index=0)
    amount = st.number_input("المبلغ", min_value=0.0, value=1.0, step=1.0, format="%.3f")
    st.markdown('<p style="text-align:center;color:#cf5b99;font-size:1.8rem;">⇅</p>', unsafe_allow_html=True)
    to_currency = st.selectbox("العملة المراد التحويل إليها", currency_options, index=4)

    if st.button("✨ تحويل ✨"):
        source_code = option_to_code[from_currency]
        target_code = option_to_code[to_currency]
        # تحويل المبلغ إلى العملة الأساسية (BHD)، ثم إلى العملة المطلوبة.
        amount_in_bhd = amount / RATES[source_code]
        converted_amount = amount_in_bhd * RATES[target_code]
        exchange_rate = RATES[target_code] / RATES[source_code]

        st.markdown(
            f'<div class="result-box">النتيجة<br>{amount:,.3f} {SYMBOLS[source_code]} '
            f'= {converted_amount:,.3f} {SYMBOLS[target_code]}<br>'
            f'<span style="font-size:1rem">{CURRENCY_NAMES[target_code]}</span></div>',
            unsafe_allow_html=True
        )
        st.markdown(
            f'<p class="small-note">1 {source_code} = {exchange_rate:.5f} {target_code}</p>',
            unsafe_allow_html=True
        )

st.markdown(
    '<p class="small-note">تنبيه: أسعار الصرف المستخدمة ثابتة وتقريبية، '
    'ولا تمثل أسعار العملات اللحظية في السوق.</p>',
    unsafe_allow_html=True
)
