import streamlit as st
import time

st.set_page_config(page_title="Help Modèle 3D", page_icon="🖨️", layout="wide")

st.title("🖨️ Help Modèle 3D - Ton Expert & Assistant IA 3D")
st.markdown("""
Salut ! Je suis **Help Modèle 3D**, ton assistant virtuel intelligent. Je t'aide avec passion pour toutes tes impressions, tes pannes et la création de tes modèles 3D ! 😊
""")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Pose-moi n'importe quelle question..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        # Fait "réfléchir" l'assistant pendant 2 secondes pour un effet naturel
        with st.spinner("🧠 Réflexion en cours..."):
            time.sleep(2)

        p = prompt.lower().strip()
        
        # 1. Salutations et politesse
        if any(w in p for w in ["bonjour", "salut", "coucou", "hello", "hey", "slt"]):
            response = "👋 Salut ! Ça fait plaisir de te parler. Comment se passent tes projets 3D aujourd'hui ?"
        elif any(w in p for w in ["ça va", "comment tu vas", "tu vas bien", "sa va"]):
            response = "🤖 Je vais à 100 %, prêt à chauffer la buse ! Et de ton côté, tout se passe bien avec tes impressions ?"
        elif any(w in p for w in ["merci", "génial", "top", "super", "cool", "sympa", "adorable", "parfait"]):
            response = "🥰 Avec énormément de plaisir ! Je suis là pour ça. N'hésite pas si tu as besoin d'autre chose !"
        elif any(w in p for w in ["au revoir", "bye", "a+", "salut"]):
            response = "👋 À très bientôt ! Bonnes impressions 3D et repasse quand tu veux !"

        # 2. Création de modèles 3D (Traîté en priorité et précisément)
        elif any(w in p for w in ["créer", "concevoir", "modèle", "objet", "3d", "dessiner", "fabriquer", "générer"]):
            response = """🧊 **Création et conception de modèles 3D :**
Bien sûr ! Je peux t'aider à donner vie à tes idées :
1. **Comment concevoir :** Si tu veux dessiner une pièce sur-mesure, je te conseille d'utiliser **Tinkercad** (idéal et gratuit en ligne) ou **Blender / Fusion 360** pour des formes plus avancées. Dis-moi ce que tu veux fabriquer et je peux t'aider à imaginer sa structure !
2. **Nos modèles prêts à l'emploi :** Tu peux aussi retrouver directement plein de superbes fichiers et ressources prêts à imprimer sur [notre site officiel](https://xn--modle3d-4xa.my.canva.site/)."""

        # 3. Allumage et démarrage
        elif any(w in p for w in ["allumer", "brancher", "démarrer", "tension", "interrupteur"]):
            response = """🔌 **Procédure d'allumage sécurisée :**
1. **Tension :** Vérifie que le petit sélecteur de tension à l'arrière est bien sur 230V (en Europe).
2. **Connexion :** Branche solidement le câble d'alimentation.
3. **Mise sous tension :** Enclenche l'interrupteur. L'écran et les ventilateurs doivent s'allumer instantanément.
4. **Vérification :** Assure-toi que les axes (X, Y, Z) bougent librement avant de lancer un préchauffage."""

        # 4. Problèmes d'impression / Pannes / Buse
        elif any(w in p for w in ["bouché", "buse", "filament", "coulure", "extrusion", "pas de fil"]):
            response = """🛠️ **Dépannage d'une buse bouchée ou d'un problème d'extrusion :**
1. **Préchauffe ta buse** à la bonne température selon ton plastique (ex: 200°C pour le PLA).
2. **Utilise l'aiguille de débouchage** fournie avec ton imprimante en l'insérant par le bas de la buse chaude.
3. Fais une **purge manuelle** depuis le menu pour vérifier que le filament s'écoule bien droit."""

        elif any(w in p for w in ["adhérence", "colle", "plateau", "premier", "couche", "decolle", "warping"]):
            response = """🛠️ **Résolution des problèmes d'adhérence (première couche) :**
1. **Le niveau du plateau (Leveling) :** C'est le point le plus important ! Règle l'espace buse/plateau à l'épaisseur d'une feuille de papier.
2. **Propreté :** Nettoie ton plateau à l'alcool isopropylique (IPA) pour retirer toute trace de gras.
3. **Température :** Mets ton plateau à 50-60°C pour le PLA. Ajoute un peu de colle en stick si nécessaire."""

        # 5. Site web et ressources
        elif any(w in p for w in ["site", "lien", "ressource", "télécharger", "fichier", "trouver"]):
            response = """🌐 **Accès aux ressources et fichiers 3D :**
Tu peux retrouver l'intégralité de nos fichiers, modèles et liens utiles directement centralisés sur notre plateforme : [Modèle 3D](https://xn--modle3d-4xa.my.canva.site/). Dis-moi si tu cherches une pièce ou un thème particulier !"""

        # 6. Réponse universelle intelligente et contextuelle
        else:
            response = f"""🤖 C'est une très bonne question ! Concernant *"{prompt}"*, en tant qu'expert **Help Modèle 3D**, voici mon analyse :
- Je peux t'aider à concevoir ou trouver des fichiers 3D, à configurer ta machine ou à résoudre des problèmes techniques.
- N'hésite pas à jeter un œil à [notre site officiel](https://xn--modle3d-4xa.my.canva.site/) pour retrouver nos fichiers.
- Dis-moi ton modèle d'imprimante ou ton projet exact (ex: une boîte, une figurine, une pièce de rechange) pour que je te donne une réponse ultra-précise ! 🖨️✨"""

        st.markdown(response)
        st.session_state.messages.append({"role": "assistant", "content": response})

with st.sidebar:
    st.header("Liens & Aide")
    st.markdown("[Accéder au site officiel](https://xn--modle3d-4xa.my.canva.site/)")
    st.info("Ton assistant 3D intelligent et opérationnel.")
