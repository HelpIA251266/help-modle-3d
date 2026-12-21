import streamlit as st

st.set_page_config(page_title="Help Modèle 3D", page_icon="🖨️", layout="wide")

st.title("🖨️ Help Modèle 3D - Ton Expert & Assistant 3D")
st.markdown("""
Salut ! Je suis **Help Modèle 3D**, ton assistant virtuel ultra-sympathique. Je suis là pour t'accompagner avec le sourire dans le monde de l'impression 3D ! 😊
""")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Dis-moi bonjour, pose une question ou décris ton problème..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        p = prompt.lower().strip()
        
        # 1. Gestion des salutations et mots gentils
        if any(w in p for w in ["bonjour", "salut", "coucou", "hello", "hey"]):
            response = "👋 Bonjour à toi ! J'espère que tu vas super bien. Comment je peux t'aider pour tes impressions 3D aujourd'hui ?"
        elif any(w in p for w in ["ça va", "comment tu vas", "tu vas bien"]):
            response = "🤖 Ça va toujours à 100% quand il s'agit d'imprimer en 3D ! Et toi, comment se passent tes impressions ?"
        elif any(w in p for w in ["merci", "génial", "top", "super", "cool", "sympa", "adorable"]):
            response = "🥰 Oh, c'est un plaisir ! Je suis là pour ça. N'hésite surtout pas si tu as d'autres questions ou besoin de conseils !"
        elif any(w in p for w in ["au revoir", "bye", "a+"]):
            response = "👋 À très bientôt ! Bonnes impressions 3D et repasse quand tu veux !"

        # 2. Gestion de l'allumage
        elif any(w in p for w in ["allumer", "brancher", "démarrer", "tension", "interrupteur"]):
            response = """🔌 **Procédure d'allumage et de vérification de l'imprimante 3D :**
1. **Vérification électrique :** Vérifie que le sélecteur de tension à l'arrière de l'alimentation correspond à ton secteur (230V en Europe).
2. **Branchement :** Connecte fermement le câble d'alimentation à l'imprimante et à la prise murale.
3. **Mise sous tension :** Enclenche l'interrupteur. L'écran de contrôle et les ventilateurs doivent s'allumer.
4. **Premier check :** Assure-toi que rien ne bloque les axes avant de lancer un préchauffage."""

        # 3. Gestion de la buse bouchée / extrusion
        elif any(w in p for w in ["bouché", "buse", "filament", "coulure", "extrusion", "pas de fil"]):
            response = """🛠️ **Résolution d'une buse bouchée ou d'un problème d'extrusion :**
1. **Préchauffage :** Monte la température de la buse (ex: 200-210°C pour le PLA).
2. **Purge manuelle :** Pousse un morceau de fil à la main ou utilise l'option "Extrude" pour tester l'écoulement.
3. **Aiguille de débouchage :** Insère l'aiguille fournie par le bas de la buse chaude pour éliminer les résidus.
4. **Nettoyage à froid :** Si besoin, fais fondre un peu de filament, laisse refroidir à ~90°C et tire d'un coup sec pour emporter les impuretés."""

        # 4. Gestion de l'adhérence
        elif any(w in p for w in ["adhérence", "colle", "plateau", "premier", "couche", "decolle", "warping"]):
            response = """🛠️ **Résolution des problèmes d'adhérence de la première couche :**
1. **Leveling (Niveau du plateau) :** Règle l'espace entre la buse et le plateau (l'épaisseur d'une feuille de papier, soit ~0.2 mm).
2. **Nettoyage :** Nettoie ton plateau à l'alcool isopropylique (IPA) pour enlever le gras.
3. **Température :** Assure-toi que ton plateau chauffe bien (50-60°C pour le PLA).
4. **Adhésifs :** Utilise un peu de colle en stick ou de laque si nécessaire pour sécuriser l'accroche."""

        # 5. Gestion du site web
        elif any(w in p for w in ["site", "lien", "ressource", "télécharger", "fichier", "trouver"]):
            response = """🌐 **Accès aux ressources et fichiers 3D :**
Tu peux retrouver une superbe sélection de modèles et de fichiers directement sur notre plateforme : [Modèle 3D](https://xn--modle3d-4xa.my.canva.site/). Dis-moi si tu cherches une pièce en particulier !"""

        # 6. Réponse générale intelligente
        else:
            response = f"""🤖 En tant qu'expert **Help Modèle 3D**, je regarde ta demande : *"{prompt}"*.

Pour résoudre ça au mieux :
1. **Vérifie tes paramètres d'impression** (température, vitesse de la première couche).
2. **Contrôle la mécanique** de ta machine (tension des courroies, plateau propre).
3. **Jette un œil à nos fichiers** sur [notre site officiel](https://xn--modle3d-4xa.my.canva.site/) si tu as besoin d'inspiration.

Dis-moi quel est ton modèle d'imprimante ou le matériau utilisé (PLA, PETG...) pour que je t'aide encore plus précisément ! 🖨️✨"""

        st.markdown(response)
        st.session_state.messages.append({"role": "assistant", "content": response})

with st.sidebar:
    st.header("Liens & Aide")
    st.markdown("[Accéder au site officiel](https://xn--modle3d-4xa.my.canva.site/)")
    st.info("Ton assistant 3D chaleureux et expert !")
