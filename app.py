import streamlit as st

st.set_page_config(page_title="Help Modèle 3D", page_icon="🖨️", layout="wide")

st.title("🖨️ Help Modèle 3D - Expert en Impression 3D")
st.markdown("""
Je suis **Help Modèle 3D**, ton assistant technique spécialisé. Je suis là pour t'aider à :
- 🔌 **Allumer et configurer** n'importe quelle imprimante 3D ( Ender, Prusa, Bambu Lab, Anycubic, etc. ).
- 🛠️ **Résoudre les pannes et problèmes** (buse bouchée, problèmes de première couche, warping, stringing, sous-extrusion).
- 📂 **Orienter vers des fichiers et modèles** (et te guider vers [notre site officiel](https://xn--modle3d-4xa.my.canva.site/) pour télécharger nos ressources).
""")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Décris ton problème ou ta question sur l'impression 3D..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        p = prompt.lower()
        
        # Logique experte par mots-clés pour de vraies réponses techniques
        if any(w in p for w in ["allumer", "brancher", "démarrer", "tension", "interrupteur"]):
            response = """🔌 **Procédure d'allumage et de vérification de l'imprimante 3D :**
1. **Vérification électrique :** Vérifie que le sélecteur de tension à l'arrière de l'alimentation correspond à ton pays (230V en Europe / 115V aux USA).
2. **Branchement :** Connecte le câble d'alimentation fermement à l'imprimante puis à la prise murale terre.
3. **Mise sous tension :** Enclenche l'interrupteur principal. L'écran de contrôle et les ventilateurs doivent s'allumer instantanément.
4. **Premier check :** Assure-toi que rien ne bloque les axes (X, Y, Z) avant de lancer un home ou un préchauffage."""

        elif any(w in p for w in ["bouché", "buse", "filament", "coulure", "extrusion", "pas de fil"]):
            response = """🛠️ **Résolution d'une buse bouchée ou d'un problème d'extrusion :**
1. **Préchauffage :** Monte la température de la buse à une température adaptée au filament (ex: 200-210°C pour le PLA, 240°C pour l'ABS).
2. **Purge manuelle :** Pousse un morceau de fil à la main dans l'extrudeur ou utilise l'option "Extrude" du menu pour voir si le plastique s'écoule droit.
3. **Méthode de l'aiguille (Acupuncture de buse) :** Insère l'aiguille de débouchage fournie avec ton imprimante directement par le bas de la buse chaude pour éliminer les résidus carbonisés.
4. **Nettoyage à froid (Atomic Pull) :** Si le bouchon persiste, fais fondre un peu de nylon ou de PLA, laisse refroidir à ~90°C et tire d'un coup sec pour emporter les impuretés."""

        elif any(w in p for w in ["adhérence", "colle", "plateau", "premier", "couche", "decolle", "warping"]):
            response = """🛠️ **Résolution des problèmes d'adhérence de la première couche :**
1. **Leveling (Niveau du plateau) :** C'est la cause n°1 ! Règle l'espace entre la buse et le plateau (généralement l'épaisseur d'une feuille de papier, soit ~0.2 mm) aux 4 coins et au centre.
2. **Nettoyage :** Nettoie minutieusement ton plateau en verre ou magnétique à l'alcool isopropylique (IPA) pour enlever les traces de doigts et le gras.
3. **Température :** Assure-toi que ton plateau chauffe correctement (autour de 50-60°C pour le PLA, 70-80°C pour le PETG).
4. **Adhésifs :** Utilise un peu de colle en stick ou de laque pour améliorer l'accroche si nécessaire."""

        elif any(w in p for w in ["site", "lien", "ressource", "télécharger", "fichier", "trouver"]):
            response = """🌐 **Accès aux ressources et fichiers 3D :**
Tu peux retrouver une sélection de modèles, de fichiers et de liens utiles directement centralisés sur notre plateforme : [Modèle 3D](https://xn--modle3d-4xa.my.canva.site/). 
*Dis-moi quel type de modèle ou de pièce tu cherches précisément, je peux t'aider à concevoir les paramètres d'impression idéaux !*"""

        else:
            response = f"""🤖 En tant qu'expert **Help Modèle 3D**, voici mon analyse concernant ta demande : *"{prompt}"*.

Pour régler ce type de situation efficacement en impression 3D, voici les étapes à suivre :
1. **Vérifie tes paramètres de slicer** (température, vitesse de la première couche, rétraction).
2. **Contrôle la mécanique** de ton imprimante (tension des courroies, pas de jeu dans les axes).
3. **Consulte nos fichiers partagés** si tu as besoin d'un modèle de test sur [notre site officiel](https://xn--modle3d-4xa.my.canva.site/).

N'hésite pas à me donner plus de détails (le modèle de ton imprimante, le matériau utilisé comme le PLA/PETG, ou les symptômes exacts) pour que je te donne une solution sur-mesure !"""

        st.markdown(response)
        st.session_state.messages.append({"role": "assistant", "content": response})

with st.sidebar:
    st.header("Liens & Aide")
    st.markdown("[Accéder au site officiel](https://xn--modle3d-4xa.my.canva.site/)")
    st.info("Ton assistant technique 3D personnalisé.")
