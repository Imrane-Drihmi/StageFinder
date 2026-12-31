import streamlit as st
import pandas as pd
import pydeck as pdk

from lecture_cv import lire_cv, normaliser
from profil import creer_profil
from score import calculer_scores


st.set_page_config(
    page_title="StageFinder",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 StageFinder")
st.subheader("Plateforme de recommandation de stages")
st.write("Importez votre CV pour découvrir les entreprises adaptées à votre profil.")

st.sidebar.header("Importer votre CV")

fichier = st.sidebar.file_uploader(
    "Choisir votre CV",
    type=["pdf", "docx"]
)

if fichier is not None:
    texte = lire_cv(fichier)
    texte = normaliser(texte)
    profil = creer_profil(texte)

    st.success("CV analysé avec succès !")

    st.sidebar.header("Votre profil")

    competences = st.sidebar.multiselect(
        "Vos compétences",
        options=[
            "python", "sql", "machine learning",
            "deep learning", "pandas", "power bi",
            "excel", "statistiques"
        ],
        default=profil["competences"]
    )

    domaines = [
        "Data & IA",
        "Finance & Comptabilité"
    ]

    domaine = st.sidebar.selectbox(
        "Votre domaine",
        options=domaines,
        index=domaines.index(profil["domaine"])
        if profil["domaine"] in domaines else 0
    )

    ville = st.sidebar.text_input(
        "Votre ville",
        value=profil["ville"]
    )

    profil_final = {
        "competences": competences,
        "domaine": domaine,
        "ville": ville.lower()
    }

    st.header("Mon profil")

    col1, col2, col3 = st.columns(3)
    col1.metric("Compétences", len(competences))
    col2.metric("Domaine", domaine)
    col3.metric("Ville", ville.capitalize())

    st.header("Entreprises recommandées")

    df = calculer_scores(profil_final)

    if df.empty:
        st.warning("Aucune entreprise trouvée.")
    else:
        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        meilleure = df.iloc[0]
        st.success(
            f"Meilleure recommandation : "
            f"{meilleure['Entreprise']} "
            f"avec un score de {meilleure['Score']} %"
        )

        st.header("Localisation des entreprises")

        carte = df[["lat", "lon"]].copy()
        carte["nom"] = df["Entreprise"]
        carte["score"] = df["Score"]

        st.pydeck_chart(
            pdk.Deck(
                map_style=None,
                initial_view_state=pdk.ViewState(
                    latitude=carte["lat"].mean(),
                    longitude=carte["lon"].mean(),
                    zoom=7,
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
                tooltip={
                    "text": "{nom} - Score : {score}%"
                }
            )
        )
else:
    st.info("Veuillez importer votre CV pour commencer.")

    st.markdown("""
    ### Comment ça fonctionne ?

    1. Importez votre CV.
    2. Le système extrait vos informations.
    3. Vérifiez et modifiez votre profil.
    4. Découvrez les entreprises recommandées.
    5. Consultez leur localisation sur la carte.
    """)
