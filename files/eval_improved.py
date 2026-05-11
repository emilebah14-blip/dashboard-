import streamlit as st
import pandas as pd
import os
from datetime import datetime

# Configuration de la page
st.set_page_config(
    page_title="Dashboard Employés",
    page_icon="👥",
    layout="wide"
)

# Titre principal
st.title("📊 Dashboard Gestion des Employés")
st.divider()

# Initialiser ou charger le CSV
csv_file = "employees.csv"
if not os.path.exists(csv_file):
    # Créer un fichier CSV de base s'il n'existe pas
    df = pd.DataFrame(columns=["nom", "departement", "salaire", "experience"])
    df.to_csv(csv_file, index=False)
else:
    df = pd.read_csv(csv_file)

# === SECTION 1: FILTRES ET AFFICHAGE ===
st.sidebar.title("🔍 Filtres et Actions")
st.sidebar.divider()

# Filtre par département
departements = df["departement"].unique().tolist() if len(df) > 0 else ["Aucun"]
departement = st.sidebar.selectbox(
    "Sélectionner un département",
    departements,
    key="dept_filter"
)

# Appliquer le filtre
if len(df) > 0 and departement != "Aucun":
    filtered_df = df[df["departement"] == departement].copy()
else:
    filtered_df = df.copy()

# Afficher les données filtrées
st.subheader(f"📋 Employés - {departement if departement != 'Aucun' else 'Tous les départements'}")
st.dataframe(filtered_df, use_container_width=True)

# === SECTION 2: STATISTIQUES ===
if len(filtered_df) > 0:
    st.divider()
    st.subheader("📈 Statistiques")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "👥 Nombre d'employés",
            len(filtered_df)
        )
    
    with col2:
        st.metric(
            "💰 Salaire moyen",
            f"{filtered_df['salaire'].mean():.2f} €"
        )
    
    with col3:
        st.metric(
            "⬆️ Salaire max",
            f"{filtered_df['salaire'].max():.2f} €"
        )
    
    with col4:
        st.metric(
            "📅 Exp. minimale",
            f"{filtered_df['experience'].min()} ans"
        )
    
    # Graphique des salaires
    st.subheader("📊 Distribution des salaires")
    st.bar_chart(filtered_df.set_index("nom")["salaire"])

# === SECTION 3: RECHERCHE ===
st.divider()
st.subheader("🔎 Recherche par nom")

search = st.text_input(
    "Entrer le nom d'un employé",
    placeholder="Ex: Jean Dupont"
)

if search and len(df) > 0:
    filtered_search = df[
        df["nom"].str.contains(search, case=False, na=False)
    ]
    if len(filtered_search) > 0:
        st.dataframe(filtered_search, use_container_width=True)
    else:
        st.warning(f"❌ Aucun employé trouvé contenant '{search}'")
elif search:
    st.info("ℹ️ Aucune donnée disponible")

# === SECTION 4: AJOUTER UN NOUVEL EMPLOYÉ ===
st.divider()
st.subheader("➕ Ajouter un nouvel employé")

with st.form("form_nouvel_employe", clear_on_submit=True):
    col1, col2 = st.columns(2)
    
    with col1:
        nom = st.text_input(
            "Nom complet",
            placeholder="Ex: Jean Dupont"
        )
        salaire = st.number_input(
            "Salaire (€)",
            min_value=0,
            step=100,
            value=2500
        )
    
    with col2:
        departement_new = st.selectbox(
            "Département",
            ["IT", "HR", "Finance", "Marketing", "Ventes", "Autres"],
            key="dept_new"
        )
        experience = st.number_input(
            "Expérience (années)",
            min_value=0,
            max_value=60,
            step=1,
            value=0
        )
    
    submitted = st.form_submit_button("✅ Ajouter l'employé", use_container_width=True)
    
    if submitted:
        if nom:
            # Créer un nouveau DataFrame avec le nouvel employé
            new_employee = pd.DataFrame({
                "nom": [nom],
                "departement": [departement_new],
                "salaire": [salaire],
                "experience": [experience]
            })
            
            # Charger les données existantes et ajouter la nouvelle
            existing_df = pd.read_csv(csv_file) if os.path.exists(csv_file) else pd.DataFrame()
            updated_df = pd.concat([existing_df, new_employee], ignore_index=True)
            updated_df.to_csv(csv_file, index=False)
            
            st.success(f"✅ L'employé '{nom}' a été ajouté avec succès!")
            st.rerun()
        else:
            st.error("❌ Veuillez entrer un nom")

# === SECTION 5: MODIFIER UN EMPLOYÉ (optionnel) ===
if len(df) > 0:
    st.divider()
    st.subheader("✏️ Modifier un employé")
    
    employe_to_edit = st.selectbox(
        "Sélectionner un employé à modifier",
        df["nom"].tolist(),
        key="edit_employe"
    )
    
    if employe_to_edit:
        # Récupérer les données de l'employé
        employe_data = df[df["nom"] == employe_to_edit].iloc[0]
        
        with st.form("form_modifier_employe"):
            col1, col2 = st.columns(2)
            
            with col1:
                new_salaire = st.number_input(
                    "Nouveau salaire (€)",
                    value=int(employe_data["salaire"]),
                    step=100
                )
                new_experience = st.number_input(
                    "Nouvelle expérience (années)",
                    value=int(employe_data["experience"]),
                    step=1
                )
            
            with col2:
                new_departement = st.selectbox(
                    "Nouveau département",
                    ["IT", "HR", "Finance", "Marketing", "Ventes", "Autres"],
                    index=["IT", "HR", "Finance", "Marketing", "Ventes", "Autres"].index(employe_data["departement"]),
                    key="edit_dept"
                )
            
            submit_edit = st.form_submit_button("💾 Mettre à jour", use_container_width=True)
            
            if submit_edit:
                # Mettre à jour les données
                df.loc[df["nom"] == employe_to_edit, "salaire"] = new_salaire
                df.loc[df["nom"] == employe_to_edit, "experience"] = new_experience
                df.loc[df["nom"] == employe_to_edit, "departement"] = new_departement
                
                df.to_csv(csv_file, index=False)
                st.success(f"✅ Les données de '{employe_to_edit}' ont été mises à jour!")
                st.rerun()

# === SECTION 6: SUPPRIMER UN EMPLOYÉ (optionnel) ===
if len(df) > 0:
    st.divider()
    st.subheader("🗑️ Supprimer un employé")
    
    employe_to_delete = st.selectbox(
        "Sélectionner un employé à supprimer",
        df["nom"].tolist(),
        key="delete_employe"
    )
    
    if st.button("🗑️ Supprimer cet employé", use_container_width=True):
        df = df[df["nom"] != employe_to_delete]
        df.to_csv(csv_file, index=False)
        st.success(f"✅ L'employé '{employe_to_delete}' a été supprimé!")
        st.rerun()

# === FOOTER ===
st.divider()
st.caption(f"📅 Dernière mise à jour: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
