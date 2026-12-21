import streamlit as st
import time

st.set_page_config(page_title="Help Modèle 3D", page_icon="🖨️", layout="wide")

st.title("🖨️ Help Modèle 3D - Ton Assistant Expert & Intelligent")
st.markdown("""
Salut ! Je suis **Help Modèle 3D**, ton assistant virtuel intelligent. Je prends le temps de réfléchir à tes demandes pour t'aider au mieux sur la création 3D, les pannes d'impression et nos ressources ! 😊
""")

# Initialisation de l'historique des messages
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Pose-moi ta question sur l'impression ou la création 3D..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Simulation d'une réflexion de 5 secondes demandée
    with st.chat_message("assistant"):
        with st.spinner("🧠 Réflexion en cours (analyse de la demande 3D)..."):
            time.sleep(5)  # Fait patienter exactement 5 secondes

        p = prompt.lower().strip()
        
        # Logique intelligente et contextuelle
        if any(w in p for w in ["bonjour", "salut", "coucou", "hello", "hey"]):
            response = "👋 Bonjour à toi ! C'est un plaisir de t'aider. Qu'est-ce qu'on imprime ou qu'on conçoit ensemble aujourd'hui ?"
        elif any(w in p for w in ["ça va", "comment tu vas", "tu vas bien"]):
            response = "🤖 Je suis une IA au top de ma forme, prête à chauffer la buse ! Et toi, comment ça se passe ?"
        elif any(w in p for w in ["merci", "génial", "top", "super", "cool", "sympa", "adorable"]):
            response = "🥰 Avec grand plaisir ! Je suis là pour ça. N'hésite pas si tu as besoin d'autre chose !"
        elif any(w in p for w in ["au revoir", "bye", "a+"]):
            response = "👋 À très bientôt ! Bonnes impressions 3D et repasse quand tu veux !"

        # Gestion précise de la création de modèles 3D
        elif any(w in p for w in ["créer", "concevoir", "modèle", "objet", "3d", "dessiner", "fabriquer"]):
            response = """🧊 **Création et conception de modèles 3D :**
En tant qu'assistant spécialisé, je peux t'aider à structurer ton projet de création :
1. **Idée et dimensions :** Dis-moi ce que tu veux fabriquer (une pièce mécanique, une figurine, un objet du quotidien), et je t'aiderai à définir ses formes.
2. **Logiciels recommandés :** Je te conseille **Tinkercad** pour débuter rapidement en ligne, ou **Blender / Fusion 360** pour du travail de précision.
3. **Nos fichiers prêts à l'emploi :** N'oublie pas que tu peux retrouver une multitude de modèles directement sur notre site officiel : [Modèle 3D](https://xn--modle3d-4xa.my.canva.site/)."""

        # Gestion des pannes et de l'allumage
        elif any(w in p for w in ["allumer", "brancher", "démarrer", "tension", "interrupteur"]):
            response = """🔌 **Procédure d'allumage et de vérification :**
1. Vérifie le sélecteur de tension à l'arrière de l'alimentation (230V en Europe).
2. Branche fermement le câble d'alimentation et enclenche l'interrupteur.
3. Assure-toi que rien ne bloque les axes avant de préchauffer."""

        elif any(w in p for w in ["bouché", "buse", "filament", "coulure", "extrusion"]):
            response = """🛠️ **Résolution de buse bouchée :**
1. Monte la température de la buse selon ton filament (ex: 200°C pour du PLA).
2. Utilise l'aiguille de débouchage fournie par le bas de la buse chaude.
3. Fais une purge manuelle pour vérifier l'écoulement du plastique."""

        elif any(w in p for w in ["adhérence", "colle", "plateau", "premier", "couche", "warping"]):
            response = """🛠️ **Résolution des problèmes d'adhérence :**
1. Règle le niveau de ton plateau (distance d'une feuille de papier).
2. Nettoie ton plateau à l'alcool isopropylique (IPA).
3. Ajoute un peu de colle en stick ou de laque si nécessaire."""

        elif any(w in p for w in ["site", "lien", "ressource", "télécharger", "fichier"]):
            response = """🌐 **Accès aux ressources et fichiers 3D :**
Tu peux retrouver tous nos modèles et fichiers partagés directement sur notre plateforme : [Modèle 3D](https://xn--modle3d-4xa.my.canva.site/)."""

        # Réponse générale ouverte et intelligente
        else:
            response = f"""🤖 J'ai analysé ta demande : *"{prompt}"*. 

Pour y répondre au mieux : en tant qu'expert **Help Modèle 3D**, je peux t'accompagner sur la création de fichiers, le choix des matériaux, le paramétrage de ton imprimante ou l'accès à nos ressources sur [notre site officiel](https://xn--modle3d-4xa.my.canva.site/). 

Dis-moi en un peu plus sur ton projet ou ton imprimante pour que je t'apporte une solution parfaite ! 🖨️✨"""

        st.markdown(response)
        st.session_state.messages.append({"role": "assistant", "content": response})

with st.sidebar:
    st.header("Liens & Aide")
    st.markdown("[Accéder au site officiel](https://xn--modle3d-4xa.my.canva.site/)")
    st.info("Assistant intelligent avec temps de réflexion intégré.")
