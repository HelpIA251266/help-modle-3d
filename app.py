import streamlit as st

st.set_page_config(page_title="Help Modèle 3D", page_icon="🖨️", layout="wide")

st.title("🖨️ Help Modèle 3D - Votre Assistant d'Impression 3D")
st.markdown("""
Bienvenue sur **Help Modèle 3D** ! Je suis là pour vous aider à :
- 🔌 Allumer et configurer vos imprimantes 3D en toute sécurité.
- 🛠️ Résoudre vos problèmes d'impression (adhérence, température, etc.).
- 🌐 Retrouver toutes nos ressources et fichiers sur notre site officiel : [Modèle 3D](https://xn--modle3d-4xa.my.canva.site/)
""")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Posez votre question sur l'impression 3D..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        p = prompt.lower()
        if "site" in p or "lien" in p or "ressource" in p:
            response = "Vous pouvez retrouver tous nos modèles et fichiers directement sur notre site officiel : [Modèle 3D](https://xn--modle3d-4xa.my.canva.site/)."
        elif "panne" in p or "problème" in p or "rate" in p or "bouché" in p:
            response = "🛠️ **Résolution de problèmes :** Vérifiez la température de votre buse, le niveau de votre plateau et l'adhérence. Quel est le problème exact ?"
        elif "allumer" in p or "démarrer" in p:
            response = "🔌 Pour allumer votre imprimante 3D : vérifiez l'interrupteur d'alimentation à l'arrière, assurez-vous de la tension, puis branchez-la."
        else:
            response = f"Je suis **Help Modèle 3D**. Concernant votre demande (*{prompt}*), consultez les tutoriels et fichiers sur [notre site web](https://xn--modle3d-4xa.my.canva.site/) !"
        
        st.markdown(response)
        st.session_state.messages.append({"role": "assistant", "content": response})

with st.sidebar:
    st.header("Liens & Aide")
    st.markdown("[Accéder au site officiel](https://xn--modle3d-4xa.my.canva.site/)")
    st.info("Assistant 100% gratuit et opérationnel.")
