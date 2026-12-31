import streamlit as st
import pandas as pd
import pydeck as pdk

from lecture_cv import lire_cv, normaliser
from profil import creer_profil
from score import calculer_scores
from villes import VILLES


st.set_page_config(page_title="StageFinder", page_icon="🎓", layout="wide")

st.title("🎓 StageFinder")
st.subheader("Système de recommandation des stages")
st.write(
    "Importez votre CV pour analyser votre profil et découvrir les entreprises "
    "qui correspondent le mieux à vos compétences, à votre domaine et à votre ville."
)

st.sidebar.header("Importer votre CV")
fichier = st.sidebar.file_uploader("Choisir votre CV", type=["pdf", "docx"])

if fichier is not None:
    texte = normaliser(lire_cv(fichier))
    profil = creer_profil(texte)
    st.success("CV analysé. Vérifiez les informations détectées dans le panneau latéral.")

    st.sidebar.header("Vérifier votre profil")
    options_competences = [
        "python", "sql", "machine learning", "deep learning",
        "pandas", "power bi", "excel", "statistiques"
    ]
    competences = st.sidebar.multiselect(
        "Vos compétences",
        options=options_competences,
        default=[c for c in profil["competences"] if c in options_competences]
    )

    domaines = ["Data & IA", "Finance & Comptabilité"]
    domaine = st.sidebar.selectbox(
        "Votre domaine",
        options=domaines,
        index=domaines.index(profil["domaine"]) if profil["domaine"] in domaines else 0
    )
    ville = st.sidebar.text_input(
        "Votre ville (ex. rabat, sale, casablanca)",
        value=profil["ville"]
    ).strip().lower()

    st.header("Mon profil")
    col1, col2, col3 = st.columns(3)
    col1.metric("Compétences", len(competences))
    col2.metric("Domaine", domaine)
    col3.metric("Ville", ville.capitalize() if ville else "Non renseignée")
    st.write("**Compétences sélectionnées :** " + (", ".join(competences) if competences else "Aucune"))

    st.header("Entreprises recommandées")
    if not ville:
        st.warning("Veuillez saisir votre ville.")
    elif ville not in VILLES:
        st.warning("Ville non reconnue. Utilisez une ville disponible dans le projet.")
    else:
        profil_final = {"competences": competences, "domaine": domaine, "ville": ville}
        df = calculer_scores(profil_final)

        if df.empty:
            st.warning("Aucune entreprise trouvée dans le fichier entreprises.csv.")
        else:
            st.caption(
                "Les entreprises sont classées selon la correspondance des compétences, "
                "du domaine et la proximité géographique."
            )
            st.dataframe(
                df.drop(columns=["lat", "lon"]),
                use_container_width=True,
                hide_index=True
            )
            meilleure = df.iloc[0]
            st.success(
                f"Meilleure correspondance : {meilleure['Entreprise']} "
                f"avec un score de {meilleure['Score']} %."
            )

            st.header("Localisation des entreprises")
            carte = df[["lat", "lon"]].copy()
            carte["nom"] = df["Entreprise"]
            carte["score"] = df["Score"]
            st.pydeck_chart(
                pdk.Deck(
                    initial_view_state=pdk.ViewState(
                        latitude=carte["lat"].mean(),
                        longitude=carte["lon"].mean(),
                        zoom=6,
                        pitch=0
                    ),
                    layers=[
                        pdk.Layer(
                            "ScatterplotLayer",
                            data=carte,
                            get_position="[lon, lat]",
                            get_radius=1500,
                            get_fill_color=[0, 120, 255],
                            pickable=True
                        )
                    ],
                    tooltip={"text": "{nom} — Score : {score}%"}
                )
            )
else:
    st.info("Veuillez importer votre CV au format PDF ou DOCX pour commencer.")
    st.markdown("""
    ### Comment fonctionne StageFinder ?

    1. Importez votre CV.
    2. Le système extrait et analyse son contenu.
    3. Les compétences, le domaine et la ville sont détectés.
    4. Vérifiez ou modifiez les informations de votre profil.
    5. Consultez les entreprises classées selon leur compatibilité avec votre profil.
    6. Visualisez leur localisation sur la carte.
    """)
