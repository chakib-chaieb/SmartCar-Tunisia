
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# ==========================================
# CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="SmartCar Tunisia",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded"
)

MODEL_PATH = (
    Path(__file__).resolve().parent.parent
    / "models"
    / "smartcar_random_forest_log.pkl"
)

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

model = load_model()

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.stApp {
    background: #0B1120;
    color: #F1F5F9;
    font-family: 'Inter', sans-serif;
}

[data-testid="stSidebar"] {
    background: #111B2E;
    border-right: 1px solid #24334B;
}

[data-testid="stSidebar"] * {
    color: #E2E8F0;
}

.main-title {
    font-size: 34px;
    font-weight: 800;
    color: #F8FAFC;
    margin-bottom: 5px;
}

.subtitle {
    color: #94A3B8;
    font-size: 14px;
    margin-bottom: 28px;
}

.section-title {
    font-size: 20px;
    font-weight: 700;
    color: #F1F5F9;
    margin: 15px 0;
}

.metric-card {
    background: linear-gradient(135deg, #17243B, #132039);
    border: 1px solid #293B58;
    padding: 22px;
    border-radius: 14px;
    min-height: 115px;
}

.metric-label {
    color: #94A3B8;
    font-size: 13px;
    margin-bottom: 12px;
}

.metric-value {
    color: #F8FAFC;
    font-size: 25px;
    font-weight: 800;
}

.result-card {
    background: linear-gradient(120deg, #142D4D, #173D64);
    border: 1px solid #2874B8;
    border-radius: 18px;
    padding: 30px;
    text-align: center;
    margin-top: 25px;
}

.result-label {
    color: #B9D8F5;
    font-size: 15px;
}

.result-price {
    color: #FFFFFF;
    font-size: 42px;
    font-weight: 800;
    margin: 12px 0;
}

.result-note {
    color: #B9D8F5;
    font-size: 12px;
}

div.stButton > button {
    background: linear-gradient(90deg, #1677D2, #2698F0);
    color: white;
    border: none;
    border-radius: 10px;
    height: 50px;
    font-weight: 700;
    font-size: 15px;
    width: 100%;
}

div.stButton > button:hover {
    background: #238DE5;
    color: white;
    border: none;
}

div[data-baseweb="input"] input,
div[data-baseweb="select"] > div {
    background-color: #17243B;
    color: #F8FAFC;
    border-color: #344761;
}

label {
    color: #CBD5E1 !important;
}

hr {
    border-color: #293B58;
}

.footer {
    color: #64748B;
    font-size: 12px;
    text-align: center;
    padding: 25px 0;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:
    st.markdown("# 🚗 SmartCar")
    st.markdown("### <span style='color:#38A5F5'>TUNISIA</span>",
                unsafe_allow_html=True)

    st.divider()

    page = st.radio(
        "NAVIGATION",
        ["Dashboard", "À propos"],
        label_visibility="visible"
    )

    st.divider()

    st.markdown("### 🧠 Intelligence artificielle")
    st.caption("Random Forest + Log Transformation")

    st.markdown("### 📍 Marché tunisien")
    st.caption("Estimation des prix des voitures d'occasion")

    st.divider()
    st.caption("SmartCar Tunisia © 2026")


# ==========================================
# DASHBOARD
# ==========================================

if page == "Dashboard":

    st.markdown(
        '<div class="main-title">Dashboard</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Plateforme intelligente d’estimation '
        'des prix automobiles en Tunisie.</div>',
        unsafe_allow_html=True
    )

    # Top information cards
    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">TECHNOLOGIE</div>
            <div class="metric-value">Machine Learning</div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">MODÈLE</div>
            <div class="metric-value">Random Forest</div>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">MARCHÉ</div>
            <div class="metric-value">Tunisie 🇹🇳</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown(
        '<div class="section-title">🚘 Informations du véhicule</div>',
        unsafe_allow_html=True
    )

    st.caption("Remplissez les caractéristiques pour obtenir une estimation.")

    with st.form("car_form"):

        st.markdown("#### Informations générales")

        col1, col2, col3 = st.columns(3)

        with col1:
            brand = st.text_input(
                "Marque",
                placeholder="Ex: Volkswagen"
            )

        with col2:
            model_name = st.text_input(
                "Modèle",
                placeholder="Ex: Golf"
            )

        with col3:
            year = st.number_input(
                "Année",
                min_value=1950,
                max_value=2026,
                value=2020
            )

        st.markdown("#### Caractéristiques techniques")

        col4, col5, col6 = st.columns(3)

        with col4:
            mileage = st.number_input(
                "Kilométrage (km)",
                min_value=0,
                value=80000,
                step=5000
            )

        with col5:
            cv = st.number_input(
                "Puissance fiscale (CV)",
                min_value=1,
                max_value=30,
                value=6
            )

        with col6:
            cylindree = st.text_input(
                "Cylindrée",
                placeholder="Ex: 1.6"
            )

        st.markdown("#### Détails du véhicule")

        col7, col8, col9 = st.columns(3)

        with col7:
            fuel = st.selectbox(
                "Carburant",
                ["Essence", "Diesel", "Hybride essence",
                 "Electrique", "Hybride", "Hybride Diesel", "GPL"]
            )

        with col8:
            transmission = st.selectbox(
                "Transmission",
                ["Manuelle", "Automatique"]
            )

        with col9:
            condition = st.selectbox(
                "État",
                ["Avec kilométrage", "Nouveau", "Non dédouanné",
                 "RS", "Pièces manquantes"]
            )

        col10, col11, col12 = st.columns(3)

        with col10:
            body = st.selectbox(
                "Carrosserie",
                ["Berline", "Compacte", "Autres", "4 x 4",
                 "Utilitaire", "Monospace", "Pick up", "Cabriolet"]
            )

        with col11:
            color = st.selectbox(
                "Couleur",
                ["Noir", "Gris", "Blanc", "Bleu", "Rouge",
                 "Autre", "Beige", "Vert", "Marron",
                 "Argent", "Jaune", "Doré", "Orange"]
            )

        with col12:
            governorate = st.selectbox(
                "Gouvernorat",
                ["Tunis", "Ariana", "Ben Arous", "Sousse",
                 "Sfax", "Nabeul", "Monastir", "Médenine",
                 "Bizerte", "Mahdia", "Gabès", "Kairouan",
                 "Gafsa", "Béja", "Jendouba", "Kasserine",
                 "Sidi Bouzid", "Zaghouan", "Le Kef",
                 "Tataouine", "Kébili", "Siliana",
                 "Tozeur", "La Manouba"]
            )

        st.markdown("")
        submitted = st.form_submit_button(
            "⚡ ESTIMER LE PRIX",
            use_container_width=True
        )

    # ======================================
    # PREDICTION
    # ======================================

    if submitted:

        if not brand.strip() or not model_name.strip():
            st.warning("Veuillez saisir la marque et le modèle.")

        elif not cylindree.strip():
            st.warning("Veuillez saisir la cylindrée.")

        else:
            input_data = pd.DataFrame([{
                "brand": brand.strip(),
                "model": model_name.strip(),
                "year": year,
                "mileage_km": mileage,
                "condition": condition,
                "cv_fiscal": cv,
                "cylindree": cylindree.strip(),
                "fuel_type": fuel,
                "transmission": transmission,
                "body_type": body,
                "color_exterior": color,
                "governorate": governorate
            }])

            try:
                prediction = float(model.predict(input_data)[0])

                st.markdown(f"""
                <div class="result-card">
                    <div class="result-label">
                        PRIX ESTIMÉ DE VOTRE VÉHICULE
                    </div>
                    <div class="result-price">
                        {prediction:,.0f} TND
                    </div>
                    <div class="result-note">
                        Estimation générée par notre modèle Machine Learning
                    </div>
                </div>
                """, unsafe_allow_html=True)

                st.info(
                    "Cette valeur est une estimation indicative basée "
                    "sur les annonces utilisées pour entraîner le modèle. "
                    "Elle ne garantit pas le prix réel de vente."
                )

            except Exception as e:
                st.error(f"Erreur de prédiction : {e}")

    st.markdown(
        '<div class="footer">SMARTCAR TUNISIA • AI-POWERED CAR VALUATION</div>',
        unsafe_allow_html=True
    )


# ==========================================
# ABOUT PAGE
# ==========================================

elif page == "À propos":

    st.markdown(
        '<div class="main-title">À propos du projet</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">SmartCar Tunisia – '
        'L’intelligence artificielle au service du marché automobile.</div>',
        unsafe_allow_html=True
    )

    st.markdown("### 🎯 Objectif")

    st.write(
        "SmartCar Tunisia est une application intelligente qui "
        "estime les prix des voitures d'occasion en Tunisie "
        "à partir de leurs caractéristiques."
    )

    st.markdown("### 🧠 Technologies")

    st.write("""
    - Python
    - Pandas et NumPy
    - Scikit-learn
    - Random Forest Regressor
    - Streamlit
    - Joblib
    """)

    st.markdown("### 📊 Modèle Machine Learning")

    st.write(
        "Le modèle utilise Random Forest avec une transformation "
        "logarithmique de la variable cible."
    )

    st.markdown("### 🇹🇳 Source des données")

    st.write(
        "Les données proviennent d'annonces de voitures d'occasion "
        "collectées sur 9annas.tn. Les estimations reflètent les "
        "caractéristiques de ces annonces et non nécessairement "
        "l'ensemble du marché tunisien."
    )
