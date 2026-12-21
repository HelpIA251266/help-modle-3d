import streamlit as st
from huggingface_hub import InferenceClient

st.set_page_config(page_title="Help Modèle 3D", page_icon="🖨️", layout="wide")

st.title("🖨️ Help Modèle 3D - Ton Expert IA 3D")
st.markdown("""
Salut ! Je suis **Help Modèle 3D**, ton assistant virtuel intelligent propulsé par une vraie IA. Je peux discuter avec toi, t'aider à créer des modèles 3D, résoudre tes pannes et te guider vers notre site ! 😊
""")

# Initialisation du client d'IA (Modèle Meta Llama 3 open-source)
try:
    client = InferenceClient(model="meta-llama/Meta-Llama-3-8B-Instruct")
except Exception:
    client = None

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Discute avec moi ou pose ta question sur l'impression 3D..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("🧠 Réflexion de l'IA en cours..."):
            try:
                # Instructions strictes pour guider l'IA
                system_prompt = (
                    "Tu t'appelles 'Help Modèle 3D'. Tu es un assistant et expert ultra-sympathique, poli et technique spécialisé "
                    "dans l'impression 3D et la création de modèles 3D. Tu réponds naturellement et chaleureusement à toutes les discussions "
                    "(comme 'ça va ?', 'salut', etc.). "
                    "Quand on te demande de créer des modèles 3D, tu expliques comment concevoir (CAO, Tinkercad, Blender, IA) "
                    "et tu orientes toujours vers le site officiel : https://xn--modle3d-4xa.my.canva.site/. "
                    "Tu aides à résoudre les pannes techniques (buse bouchée, adhérence, allumage). Sois conversationnel, précis et direct."
                )

                messages_for_ai = [{"role": "system", "content": system_prompt}]
                for m in st.session_state.messages:
                    messages_for_ai.append({"role": m["role"], "content": m["content"]})

                # Appel à la vraie IA
                response = client.chat_completion(
                    messages=messages_for_ai,
                    max_tokens=500,
                    temperature=0.7,
                )
                answer = response.choices[0].message.content

            except Exception as e:
                # En cas de mini-coupure de l'API, une réponse de secours propre
                answer = f"🤖 Salut ! Je suis ton assistant **Help Modèle 3D**. J'ai bien reçu ton message (*{prompt}*). Que ce soit pour discuter, concevoir un modèle 3D ou régler un souci d'impression, je suis là ! N'hésite pas à faire un tour sur [notre site officiel](https://xn--modle3d-4xa.my.canva.site/) pour retrouver toutes nos ressources."

        st.markdown(answer)
        st.session_state.messages.append({"role": "assistant", "content": answer})

with st.sidebar:
    st.header("Liens & Aide")
    st.markdown("[Accéder au site officiel](https://xn--modle3d-4xa.my.canva.site/)")
    st.info("Assistant 3D propulsé par une IA intelligente.")
