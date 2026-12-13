
import streamlit as st
import pandas as pd
import plotly.express as px
import sys
import joblib

from pathlib import Path

# =====================================================
# 1. CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="NetShield AI | Security Dashboard",
    page_icon="🛡️",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent
MODELS_DIR = BASE_DIR / "models"

sys.path.append(str(BASE_DIR / "src"))

from predict import prepare_new_data

MODEL_PATH = MODELS_DIR / "random_forest.pkl"
ENCODER_PATH = MODELS_DIR / "encoder.pkl"


# =====================================================
# 2. CHARGEMENT DU MODÈLE
# =====================================================

@st.cache_resource
def load_netshield_model():
    model = joblib.load(MODEL_PATH)
    encoder = joblib.load(ENCODER_PATH)
    return model, encoder


# =====================================================
# 3. DESIGN GLOBAL
# =====================================================

st.markdown("""
<style>

.stApp {
    background-color: #0b1120;
    color: #e2e8f0;
}

header[data-testid="stHeader"] {
    background-color: #0b1120;
}

section[data-testid="stSidebar"] {
    background-color: #111827;
    border-right: 1px solid #263449;
}

h1, h2, h3 {
    color: #f8fafc !important;
}

p, label {
    color: #cbd5e1;
}

div[data-testid="stMetric"] {
    background-color: #172235;
    border: 1px solid #263449;
    padding: 20px;
    border-radius: 12px;
}

div[data-testid="stMetricLabel"] {
    color: #94a3b8;
}

div[data-testid="stMetricValue"] {
    color: #f8fafc;
}

.hero {
    background: linear-gradient(120deg, #14233d, #172b49);
    border: 1px solid #294365;
    padding: 28px;
    border-radius: 16px;
    margin-bottom: 25px;
}

.hero h1 {
    color: #ffffff !important;
    font-size: 30px;
    margin-bottom: 8px;
}

.hero p {
    color: #b8c9df;
    font-size: 15px;
    margin-bottom: 0;
}

.section-title {
    color: #f8fafc;
    font-size: 20px;
    font-weight: 600;
    margin-top: 15px;
    margin-bottom: 15px;
}

.status {
    display: inline-block;
    background-color: #123b32;
    color: #4ade80;
    padding: 7px 13px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: bold;
}

.footer {
    text-align: center;
    color: #64748b;
    padding: 25px;
    font-size: 12px;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 4. NAVIGATION
# =====================================================

st.sidebar.markdown("## 🛡️ NetShield AI")
st.sidebar.caption("NETWORK SECURITY INTELLIGENCE")

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "MENU PRINCIPAL",
    [
        "Tableau de bord",
        "Analyse réseau",
        "À propos"
    ]
)

st.sidebar.markdown("---")

st.sidebar.markdown("### SYSTEM STATUS")
st.sidebar.markdown(
    '<span class="status">● Système prêt</span>',
    unsafe_allow_html=True
)

st.sidebar.markdown("""
<div class="footer">
NetShield AI<br>
Machine Learning Security
</div>
""", unsafe_allow_html=True)


# =====================================================
# 5. TABLEAU DE BORD
# =====================================================

if page == "Tableau de bord":

    # En-tête

    st.markdown("""
    <div class="hero">
        <h1>🛡️ Security Operations Dashboard</h1>
        <p>
        Surveillance et analyse intelligente des connexions réseau
        grâce au Machine Learning.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">Vue générale du réseau</div>',
        unsafe_allow_html=True
    )

    # Données du dernier test NSL-KDD

    total = 22544
    normal = 13731
    suspect = 8813

    normal_percent = normal / total * 100
    suspect_percent = suspect / total * 100

    # Cartes statistiques

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Connexions analysées",
        f"{total:,}".replace(",", " "),
        help="Nombre de connexions du jeu de test."
    )

    col2.metric(
        "Connexions normales",
        f"{normal:,}".replace(",", " "),
        f"{normal_percent:.1f}% du total"
    )

    col3.metric(
        "Connexions suspectes",
        f"{suspect:,}".replace(",", " "),
        f"{suspect_percent:.1f}% du total"
    )

    col4.metric(
        "Part suspecte",
        f"{suspect_percent:.1f}%"
    )

    st.markdown("---")

    # Graphiques

    col_chart1, col_chart2 = st.columns([1.2, 1])

    with col_chart1:

        st.subheader("Répartition du trafic")

        df = pd.DataFrame({
            "Type": ["Normales", "Suspectes"],
            "Nombre": [normal, suspect]
        })

        fig = px.pie(
            df,
            names="Type",
            values="Nombre",
            hole=0.65,
            color="Type",
            color_discrete_map={
                "Normales": "#22c55e",
                "Suspectes": "#ef4444"
            }
        )

        fig.update_traces(
            textposition="outside",
            textinfo="percent+label",
            marker=dict(line=dict(color="#0b1120", width=3))
        )

        fig.update_layout(
            paper_bgcolor="#0b1120",
            plot_bgcolor="#0b1120",
            font_color="#e2e8f0",
            showlegend=False,
            margin=dict(t=25, b=25, l=25, r=25),
            height=350
        )

        st.plotly_chart(
            fig,
            width="stretch"
        )

    with col_chart2:

        st.subheader("Statistiques des connexions")

        fig2 = px.bar(
            df,
            x="Type",
            y="Nombre",
            color="Type",
            color_discrete_map={
                "Normales": "#22c55e",
                "Suspectes": "#ef4444"
            },
            text="Nombre"
        )

        fig2.update_traces(
            texttemplate="%{text:,}",
            textposition="outside"
        )

        fig2.update_layout(
            paper_bgcolor="#0b1120",
            plot_bgcolor="#0b1120",
            font_color="#e2e8f0",
            showlegend=False,
            yaxis_title="Nombre de connexions",
            xaxis_title="",
            margin=dict(t=25, b=25, l=15, r=15),
            height=350
        )

        st.plotly_chart(
            fig2,
            width="stretch"
        )

    st.markdown("---")

    # Résumé

    st.subheader("Résumé de l'analyse")

    col_info1, col_info2 = st.columns(2)

    with col_info1:
        st.markdown("### 🟢 Trafic normal")
        st.write(
            f"{normal:,}".replace(",", " "),
            "connexions classées comme normales par le modèle."
        )

    with col_info2:
        st.markdown("### 🔴 Trafic suspect")
        st.write(
            f"{suspect:,}".replace(",", " "),
            "connexions classées comme suspectes par le modèle."
        )

    st.info(
        "Ces statistiques proviennent des prédictions déjà "
        "effectuées sur le jeu de test NSL-KDD. "
        "Elles ne représentent pas une surveillance en temps réel. "
        "Une connexion suspecte doit être vérifiée."
    )


# =====================================================
# 6. ANALYSE RÉSEAU
# =====================================================

elif page == "Analyse réseau":

    st.title("🔍 Analyse des données réseau")

    st.write(
        "Importe un fichier CSV contenant les caractéristiques "
        "des connexions réseau au format NSL-KDD."
    )

    uploaded_file = st.file_uploader(
        "Importer un fichier CSV",
        type=["csv"]
    )

    if uploaded_file is not None:

        try:

            data = pd.read_csv(uploaded_file)

            st.success("Fichier importé avec succès !")

            st.subheader("Aperçu des données")

            st.dataframe(
                data.head(10),
                width="stretch"
            )

            col1, col2 = st.columns(2)

            col1.metric("Nombre de lignes", len(data))
            col2.metric("Nombre de colonnes", len(data.columns))

            if st.button(
                "🚀 Lancer l'analyse",
                type="primary"
            ):

                with st.spinner("Analyse en cours..."):

                    model, encoder = load_netshield_model()

                    X = prepare_new_data(data, encoder)

                    predictions = model.predict(X)

                    results = data.copy()

                    results["prediction"] = [
                        "Suspect" if p == 1 else "Normal"
                        for p in predictions
                    ]

                    st.session_state["results"] = results

            if "results" in st.session_state:

                results = st.session_state["results"]

                st.markdown("---")
                st.subheader("Résultats de l'analyse")

                normal = (
                    results["prediction"] == "Normal"
                ).sum()

                suspect = (
                    results["prediction"] == "Suspect"
                ).sum()

                total = len(results)

                col1, col2, col3 = st.columns(3)

                col1.metric("Total analysé", total)
                col2.metric("Connexions normales", normal)
                col3.metric("Connexions suspectes", suspect)

                st.subheader("Répartition des résultats")

                chart_data = pd.DataFrame({
                    "Type": ["Normales", "Suspectes"],
                    "Nombre": [normal, suspect]
                })

                fig = px.pie(
                    chart_data,
                    names="Type",
                    values="Nombre",
                    hole=0.55,
                    color="Type",
                    color_discrete_map={
                        "Normales": "#22c55e",
                        "Suspectes": "#ef4444"
                    }
                )

                fig.update_layout(
                    paper_bgcolor="#0b1120",
                    font_color="#e2e8f0",
                    height=350
                )

                st.plotly_chart(
                    fig,
                    width="stretch"
                )

                st.subheader("Connexions potentiellement suspectes")

                suspicious_data = results[
                    results["prediction"] == "Suspect"
                ]

                st.dataframe(
                    suspicious_data,
                    width="stretch"
                )

                csv = results.to_csv(
                    index=False
                ).encode("utf-8")

                st.download_button(
                    label="📥 Télécharger les résultats CSV",
                    data=csv,
                    file_name="netshield_results.csv",
                    mime="text/csv"
                )

                st.warning(
                    "Une connexion classée suspecte est une alerte "
                    "du modèle. Elle doit être vérifiée avant toute "
                    "conclusion."
                )

        except Exception as e:

            st.error(f"Une erreur est survenue : {e}")


# =====================================================
# 7. À PROPOS
# =====================================================

elif page == "À propos":

    st.title("À propos de NetShield AI")

    st.markdown("""
    ## 🛡️ Présentation

    NetShield AI est une plateforme de détection des intrusions
    réseau basée sur le Machine Learning.

    Le projet utilise un modèle Random Forest optimisé,
    entraîné et évalué sur le dataset NSL-KDD.

    ## Fonctionnalités

    - Classification des connexions réseau.
    - Détection de connexions potentiellement suspectes.
    - Importation et analyse de fichiers CSV.
    - Visualisation interactive des résultats.
    - Exportation des résultats.

    ## Technologies utilisées

    - Python
    - Pandas
    - NumPy
    - Scikit-learn
    - Streamlit
    - Plotly
    """)

    st.markdown("---")

    st.caption(
        "NetShield AI | Projet de Machine Learning et cybersécurité"
    )
