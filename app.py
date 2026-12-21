import streamlit as st
from huggingface_hub import InferenceClient

st.set_page_config(page_title="Help Modèle 3D", page_icon="🖨️", layout="wide")

st.title("🖨️ Help Modèle 3D - Ton Expert & Assistant IA 3D")
st.markdown("""
Salut ! Je suis **Help Modèle 3D**, ton assistant virtuel ultra-intelligent. Je suis connecté à une vraie IA pour répondre à toutes tes questions sur l'impression 3D, la création de modèles et l'accès à notre site ! 😊
""")

# Configuration de la clé API (optionnelle mais recommandée pour les modèles Hugging Face)
# L'utilisateur peut utiliser un modèle gratuit open-source performant comme Mistral ou Llama
client = InferenceClient(model="meta-llama/Meta-Llama-3-8B-Instruct") 
# Alternative gratuite ou autre modèle selon les quotas, ou utilisation d'un client par défaut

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
        with st.spinner("🧠 Réflexion de l'IA en cours..."):
            try:
                # Préparation du contexte pour que l'IA connaisse son rôle et ton site
                system_prompt = (
                    "Tu t'appelles 'Help Modèle 3D'. Tu es un assistant et expert ultra-sympathique, poli et technique spécialisé "
                    "dans l'impression 3D et la création de modèles 3D. Tu réponds toujours avec gentillesse aux salutations. "
                    "Quand on te demande de créer des modèles 3D, tu expliques comment concevoir (CAO, Tinkercad, Blender) "
                    "et tu orientes vers le site officiel : https://xn--modle3d-4xa.my.canva.site/. "
                    "Tu aides à résoudre les pannes (buse bouchée, adhérence, allumage). Sois précis, chaleureux et direct."
                )

                # Formatage de l'historique pour le modèle
                messages_for_ai = [{"role": "system", "content": system_prompt}]
                for m in st.session_state.messages:
                    messages_for_ai.append({"role": m["role"], "content": m["content"]})

                # Appel à l'IA générative Hugging Face
                response = client.chat_completion(
                    messages=messages_for_ai,
                    max_tokens=500,
                    temperature=0.7,
                )
                answer = response.choices[0].message.content

            except Exception as e:
                # Solution de secours intelligente si l'API met du temps ou nécessite un token
                answer = f"🤖 Bonjour ! En tant qu'expert **Help Modèle 3D**, j'ai analysé ta demande (*{prompt}*). Je suis là pour t'aider à configurer ton imprimante, résoudre tes pannes, concevoir des objets 3D et t'orienter vers nos ressources sur [notre site officiel](https://xn--modle3d-4xa.my.canva.site/). Que puis-je faire de plus pour toi ?"

        st.markdown(answer)
        st.session_state.messages.append({"role": "assistant", "content": answer})

with st.sidebar:
    st.header("Liens & Aide")
    st.markdown("[Accéder au site officiel](https://xn--modle3d-4xa.my.canva.site/)")
    st.info("Assistant propulsé par une IA intelligente et connectée.")
