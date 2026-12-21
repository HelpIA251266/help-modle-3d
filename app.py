import streamlit as st

st.set_page_config(page_title="Help Modèle 3D", page_icon="🖨️", layout="wide")

st.title("🖨️ Help Modèle 3D - Ton Expert & Assistant 3D Intelligent")
st.markdown("""
Salut ! Je suis **Help Modèle 3D**, ton assistant virtuel ultra-malin. Je suis là pour t'aider à tout faire : créer des modèles, allumer ta machine, résoudre tes pannes et retrouver toutes tes ressources ! 😊
""")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Pose-moi n'importe quelle question sur l'impression 3D ou la création..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        p = prompt.lower().strip()
        
        # 1. Gestion des salutations et mots gentils
        if any(w in p for w in ["bonjour", "salut", "coucou", "hello", "hey"]):
            response = "👋 Bonjour à toi ! C'est un plaisir de t'aider. Qu'est-ce qu'on imprime ou qu'on conçoit aujourd'hui ?"
        elif any(w in p for w in ["ça va", "comment tu vas", "tu vas bien"]):
            response = "🤖 Je suis une IA au top de ma forme, prête à chauffer la buse ! Et toi, comment ça se passe ?"
        elif any(w in p for w in ["merci", "génial", "top", "super", "cool", "sympa", "adorable"]):
            response = "🥰 Avec grand plaisir ! Je suis là pour ça. N'hésite pas si tu as besoin d'autre chose !"
        elif any(w in p for w in ["au revoir", "bye", "a+"]):
            response = "👋 À très bientôt ! Bonnes impressions 3D et repasse quand tu veux !"

        # 2. Gestion de la création de modèles 3D (C'est ce qui manquait !)
        elif any(w in p for w in ["créer", "concevoir", "modèle", "objet", "3d", "dessiner", "fabriquer un objet"]):
            response = """🧊 **Création et conception de modèles 3D :**
Pour créer rapidement des modèles 3D, voici comment tu peux t'y prendre :
1. **Conception sur-mesure (CAO) :** Utilise des logiciels gratuits comme **Tinkercad** (très simple pour débuter) ou **Fusion 360 / Blender** pour des formes plus complexes.
2. **Génération rapide :** Tu peux utiliser des IA de modélisation 3D (comme *Shap-E* ou *TripoSR*) pour transformer une idée en fichier 3D.
3. **Nos ressources prêtes à l'emploi :** Tu peux aussi retrouver une multitude de modèles déjà créés et prêts à imprimer directement sur [notre site officiel](https://xn--modle3d-4xa.my.canva.site/). 

*Dis-moi quel type d'objet tu aimerais créer, et je peux t'aider à imaginer sa structure ou le logiciel idéal pour le dessiner !*"""

        # 3. Gestion de l'allumage
        elif any(w in p for w in ["allumer", "brancher", "démarrer", "tension", "interrupteur"]):
            response = """🔌 **Procédure d'allumage et de vérification de l'imprimante 3D :**
1. **Vérification électrique :** Vérifie que le sélecteur de tension à l'arrière de l'alimentation correspond à ton secteur (230V en Europe).
2. **Branchement :** Connecte fermement le câble d'alimentation à l'imprimante et à la prise murale.
3. **Mise sous tension :** Enclenche l'interrupteur. L'écran de contrôle et les ventilateurs doivent s'allumer.
4. **Premier check :** Assure-toi que rien ne bloque les axes avant de lancer un préchauffage."""

        # 4. Gestion de la buse bouchée / extrusion
        elif any(w in p for w in ["bouché", "buse", "filament", "coulure", "extrusion", "pas de fil"]):
            response = """🛠️ **Résolution d'une buse bouchée ou d'un problème d'extrusion :**
1. **Préchauffage :** Monte la température de la buse (ex: 200-210°C pour le PLA).
2. **Purge manuelle :** Pousse un morceau de fil à la main ou utilise l'option "Extrude" pour tester l'écoulement.
3. **Aiguille de débouchage :** Insère l'aiguille fournie par le bas de la buse chaude pour éliminer les résidus.
4. **Nettoyage à froid :** Si besoin, fais fondre un peu de filament, laisse refroidir à ~90°C et tire d'un coup sec pour emporter les impuretés."""

        # 5. Gestion de l'adhérence
        elif any(w in p for w in ["adhérence", "colle", "plateau", "premier", "couche", "decolle", "warping"]):
            response = """🛠️ **Résolution des problèmes d'adhérence de la première couche :**
1. **Leveling (Niveau du plateau) :** Règle l'espace entre la buse et le plateau (l'épaisseur d'une feuille de papier, soit ~0.2 mm).
2. **Nettoyage :** Nettoie ton plateau à l'alcool isopropylique (IPA) pour enlever le gras.
3. **Température :** Assure-toi que ton plateau chauffe bien (50-60°C pour le PLA).
4. **Adhésifs :** Utilise un peu de colle en stick ou de laque si nécessaire pour sécuriser l'accroche."""

        # 6. Gestion du site web
        elif any(w in p for w in ["site", "lien", "ressource", "télécharger", "fichier", "trouver"]):
            response = """🌐 **Accès aux ressources et fichiers 3D :**
Tu peux retrouver une superbe sélection de modèles et de fichiers directement sur notre plateforme : [Modèle 3D](https://xn--modle3d-4xa.my.canva.site/). Dis-moi si tu cherches une pièce en particulier !"""

        # 7. Réponse générale plus intelligente et ouverte
        else:
            response = f"""🤖 C'est une excellente question concernant : *"{prompt}"*.

En tant qu'expert de **Help Modèle 3D**, voici comment nous pouvons aborder cela :
1. **Analyse de ton besoin :** Que ce soit pour imprimer, concevoir un fichier ou régler un paramètre, chaque détail compte.
2. **Outils et astuces :** N'hésite pas à consulter les tutoriels et fichiers disponibles sur [notre site officiel](https://xn--modle3d-4xa.my.canva.site/).
3. **Personnalisation :** Précise-moi ton modèle d'imprimante (Ender, Bambu, Creality...) ou ce que tu souhaites réaliser exactement pour que je te donne une réponse sur-mesure ! 🖨️✨"""

        st.markdown(response)
        st.session_state.messages.append({"role": "assistant", "content": response})

with st.sidebar:
    st.header("Liens & Aide")
    st.markdown("[Accéder au site officiel](https://xn--modle3d-4xa.my.canva.site/)")
    st.info("Ton assistant 3D chaleureux et expert !")
