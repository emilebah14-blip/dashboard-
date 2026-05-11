# 📚 Guide Complet - Dashboard Employés Amélioré

## 📥 Installation et démarrage

### Prérequis
- Python 3.7+
- pip (gestionnaire de paquets Python)

### Installation des dépendances
```bash
pip install streamlit pandas
```

### Lancer l'application
```bash
streamlit run eval_improved.py
```

L'application ouvrira automatiquement dans votre navigateur (http://localhost:8501)

---

## 🎮 Guide d'utilisation complet

### 1. 🔍 Section Filtres (barre latérale)
- **Sélectionnez un département** dans le dropdown
- Le tableau principal se met à jour automatiquement
- Affiche uniquement les employés du département sélectionné

### 2. 📋 Affichage des données
- Tableau interactif des employés filtrés
- Vous pouvez trier les colonnes en cliquant sur l'en-tête
- Les données s'affichent en temps réel

### 3. 📈 Section Statistiques
Affiche 4 métriques clés pour le département sélectionné:
- **👥 Nombre d'employés**: Compte le total
- **💰 Salaire moyen**: Moyenne des salaires (en euros)
- **⬆️ Salaire max**: Le salaire le plus élevé
- **📅 Expérience minimale**: L'expérience la plus basse en années

Plus un graphique en barres montrant la distribution des salaires.

### 4. 🔎 Recherche par nom
- Entrez le nom (ou partie du nom) d'un employé
- La recherche est **insensible à la casse** (Jean = jean = JEAN)
- Affiche les résultats correspondants
- Messages d'aide si aucun résultat

**Exemples:**
```
"Jean" → Trouvera "Jean Dupont"
"duc" → Trouvera "Jean Dupont"
"martin" → Trouvera "Marie Martin"
```

### 5. ➕ Ajouter un nouvel employé

#### Étapes:
1. Remplissez le formulaire:
   - **Nom complet**: Ex "Sophie Leblanc"
   - **Département**: Choisissez dans la liste
   - **Salaire**: Entrez le montant en euros
   - **Expérience**: Nombre d'années

2. Cliquez sur **✅ Ajouter l'employé**

3. Un message de confirmation s'affiche
4. Le nouvel employé est ajouté au fichier CSV

#### Départements disponibles:
- IT (Informatique)
- HR (Ressources Humaines)
- Finance
- Marketing
- Ventes
- Autres

#### Validation:
- Le nom est **obligatoire**
- Le salaire minimum est 0 €
- L'expérience est entre 0 et 60 ans
- Si le formulaire n'est pas rempli correctement, une erreur s'affiche

### 6. ✏️ Modifier un employé

#### Étapes:
1. Sélectionnez l'employé à modifier dans le dropdown
2. Les champs se remplissent avec les données actuelles
3. Modifiez les valeurs souhaitées:
   - Salaire
   - Expérience
   - Département
4. Cliquez sur **💾 Mettre à jour**
5. Un message de confirmation s'affiche
6. Les données sont sauvegardées instantanément

**Important**: Vous ne pouvez pas modifier le nom via ce formulaire (design intentionnel)

### 7. 🗑️ Supprimer un employé

#### Étapes:
1. Sélectionnez l'employé à supprimer
2. Cliquez sur **🗑️ Supprimer cet employé**
3. ⚠️ **ATTENTION**: Cette action est irréversible!
4. L'employé est retiré du fichier CSV

---

## 💾 Gestion des données

### Format des fichiers
L'application utilise un fichier CSV (employees.csv) avec cette structure:

```
nom,departement,salaire,experience
Jean Dupont,IT,3500,5
Marie Martin,HR,3000,3
```

### Où sont stockées les données?
- **Emplacement**: Même dossier que le script `eval_improved.py`
- **Fichier**: `employees.csv`
- **Format**: CSV (compatible Excel)

### Sauvegardes
- Les données sont sauvegardées **automatiquement** après chaque modification
- Aucune sauvegarde manuelle nécessaire
- Vous pouvez ouvrir le CSV dans Excel si besoin

### Initialisation
- Si `employees.csv` n'existe pas, il est créé automatiquement
- Il est vide au départ (vous pouvez ajouter des employés via le formulaire)

---

## 🎨 Interface et emojis

| Élément | Emoji | Signification |
|---------|-------|---------------|
| Titre principal | 📊 | Dashboard |
| Filtres | 🔍 | Recherche/Filtre |
| Données | 📋 | Tableau/Liste |
| Statistiques | 📈 | Graphiques |
| Recherche | 🔎 | Recherche textuelle |
| Ajouter | ➕ | Création |
| Modifier | ✏️ | Édition |
| Supprimer | 🗑️ | Suppression |
| Succès | ✅ | Confirmation positive |
| Erreur | ❌ | Message d'erreur |

---

## ⚙️ Configuration avancée

### Modifier les départements disponibles
Modifiez cette ligne dans le code:
```python
["IT", "HR", "Finance", "Marketing", "Ventes", "Autres"]
```

Remplacez par vos propres départements.

### Changer la largeur de la page
Modifiez la configuration:
```python
st.set_page_config(layout="wide")  # large layout
st.set_page_config(layout="centered")  # centré
```

### Ajouter des colonnes
Vous pouvez ajouter des colonnes au CSV (ex: date_embauche, email, etc.)
Puis mettez à jour les formulaires en conséquence.

---

## 🐛 Dépannage

### Le fichier employees.csv disparaît
**Solution**: Vérifiez que vous êtes dans le bon dossier
```bash
ls -la employees.csv  # Linux/Mac
dir employees.csv     # Windows
```

### Les données ne se sauvegardent pas
- Vérifiez les permissions d'écriture du dossier
- Relancez l'application (`Ctrl+C` puis `streamlit run ...`)

### Le formulaire ne répond pas
- Actualisez la page (`Ctrl+F5`)
- Vérifiez qu'aucun champ obligatoire n'est vide

### Les modifications ne s'affichent pas
- L'application utilise `st.rerun()` qui recharge automatiquement
- Si cela ne fonctionne pas, appuyez sur `R` dans le terminal Streamlit

---

## 📊 Exemples de cas d'usage

### Exemple 1: Ajouter 5 employés
1. Cliquez sur chaque formulaire ➕
2. Remplissez les informations
3. Cliquez ✅ Ajouter

### Exemple 2: Augmenter tous les salaires IT
1. Filtrez par département "IT"
2. Pour chaque employé, cliquez ✏️
3. Augmentez le salaire
4. Cliquez 💾 Mettre à jour

### Exemple 3: Trouver tous les employés avec "Jean"
1. Allez à la section 🔎
2. Tapez "Jean"
3. Consultez les résultats

---

## 🔐 Notes de sécurité

### Sauvegarde des données
- Faites régulièrement des **copies du fichier employees.csv**
- Vous pouvez utiliser Git ou un service cloud

### Accès aux données
- N'exécutez cette application que dans un environnement de confiance
- Si vous la mettez en ligne, ajoutez une authentification

### Suppression
- Les suppressions sont **permanentes**
- Vous pouvez restaurer depuis une sauvegarde

---

## ✅ Checklist d'utilisation

- [ ] Installer Streamlit et pandas
- [ ] Placer eval_improved.py dans un dossier
- [ ] Créer un employees.csv vide (ou laisser l'app le faire)
- [ ] Lancer `streamlit run eval_improved.py`
- [ ] Ajouter des employés test
- [ ] Tester les filtres
- [ ] Tester la recherche
- [ ] Tester les modifications
- [ ] Vérifier que les données se sauvegardent

---

## 📞 Support

Pour toute question ou amélioration:
- Consultez la documentation Streamlit: https://docs.streamlit.io/
- Consultez la documentation pandas: https://pandas.pydata.org/docs/

