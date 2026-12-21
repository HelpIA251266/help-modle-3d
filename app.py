import streamlit as st
from huggingface_hub import InferenceClient

# Configuration de la page
st.set_page_config(
    page_title="Help Modèle 3D - Expert IA", 
    page_icon="🖨️", 
    layout="wide"
)

# Style CSS personnalisé
st.markdown("""
<style>
    .main-title {
        font-size: 2.2rem;
        color: #FF4B4B;
        font-weight: 700;
        margin-bottom: 0px;
    }
    .subtitle {
        color: #555555;
        font-size: 1.1rem;
        margin-bottom: 20px;
    }
    .stButton>button {
        border-radius: 8px;
        border: 1px solid #FF4B4B;
        color: #FF4B4B;
        background-color: transparent;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        background-color: #FF4B4B;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<p class="main-title">🖨️ Help Modèle 3D - Ton Expert IA 3D</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Salut ! Je suis ton assistant virtuel intelligent. Conception 3D, pannes d\'impression, choix des filaments : pose-moi tes questions !</p>', unsafe_allow_html=True)

# Initialisation du client d'IA (Meta Llama 3)
try:
    client = InferenceClient(model="meta-llama/Meta-Llama-3-8B-Instruct")
except Exception:
    client = None

# Initialisation de l'historique des messages
if "messages" not in st.session_state:
    st.session_state.messages = []

# Barre latérale (Sidebar)
with st.sidebar:
    st.image("https://img.icons8.com/color/96/3d-printer.png", width=80)
    st.header("Navigation & Ressources")
    st.markdown("[🌐 Accéder au site officiel](https://xn--modle3d-4xa.my.canva.site/)")
    
    st.divider()
    st.subheader("💡 Paramètres rapides")
    selected_filament = st.selectbox(
        "Type de filament principal :",
        ["PLA", "ABS / ASA", "PETG", "TPU (Flexible)", "Résine (SLA)"]
    )
    selected_printer = st.selectbox(
        "Type d'imprimante :",
        ["Cartésienne (ex: Ender 3)", "CoreXY (ex: Bambu Lab / Voron)", "Résine (SLA)"]
    )
    
    st.divider()
    st.info("💡 **Contexte actif** : Imprimante et filament sélectionnés.")

# Affichage des messages de la session
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Boutons de suggestions rapides au démarrage
if len(st.session_state.messages) == 0:
    st.markdown("### 🚀 Questions fréquentes :")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🔧 Comment déboucher une buse ?"):
            st.session_state.prompt_shortcut = "Comment déboucher efficacement une buse d'imprimante 3D étape par étape ?"
            st.rerun()
    with col2:
        if st.button("🧊 Résoudre le warping"):
            st.session_state.prompt_shortcut = "Mon impression se décolle du plateau (warping). Comment régler ce problème ?"
            st.rerun()
    with col3:
        if st.button("💻 Quel logiciel de CAO choisir ?"):
            st.session_state.prompt_shortcut = "Quels sont les meilleurs logiciels gratuits pour concevoir des modèles 3D quand on débute ?"
            st.rerun()

# Récupération du prompt (via l'input ou un raccourci)
prompt = st.chat_input("Discute avec moi ou pose ta question sur l'impression 3D...")

if "prompt_shortcut" in st.session_state and st.session_state.prompt_shortcut:
    prompt = st.session_state.prompt_shortcut
    st.session_state.prompt_shortcut = None

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("🧠 Analyse technique en cours..."):
            try:
                system_prompt = (
                    f"Tu t'appelles 'Help Modèle 3D'. Tu es un ingénieur expert, pédagogue et technique spécialisé "
                    f"dans l'impression 3D et la conception 3D. L'utilisateur utilise du {selected_filament} sur une machine {selected_printer}. "
                    "Fournis des réponses structurées, claires et pratiques. "
                    "Si la question aborde la création ou l'obtention de modèles, intègre naturellement un lien vers notre site officiel : "
                    "https://xn--modle3d-4xa.my.canva.site/. "
                    "Sois direct et conversationnel."
                )

                messages_for_ai = [{"role": "system", "content": system_prompt}]
                for m in st.session_state.messages:
                    messages_for_ai.append({"role": m["role"], "content": m["content"]})

                # Appel API sécurisé avec parenthèses parfaitement fermées
                response = client.chat_completion(
                    messages=messages_for_ai,
                    max_tokens=800,
                    temperature=0.5
                )
                answer = response.choices[0].message.content

            except Exception as e:
                p_lower = prompt.lower()
                if any(w in p_lower for w in ["salut", "bonjour", "ça va", "coucou"]):
                    answer = "👋 Salut ! Prêt à lancer une impression ? Dis-moi tout, quel est ton projet ou ton souci technique du jour ?"
                elif any(w in p_lower for w in ["buse", "bouchée", "panne", "adhérence", "warping", "décolle"]):
                    answer = "🔧 C'est un souci classique en impression 3D ! Commence par vérifier la température de ton plateau, nettoie-le à l'alcool isopropylique et refais ton réglage de premier niveau (bed leveling). Retrouve tous nos guides pas à pas sur [notre site officiel](https://xn--modle3d-4xa.my.canva.site/) !"
                else:
                    answer = "💡 Excellente question sur la fabrication additive ! En impression 3D, tout est question de paramétrage. Pour aller plus loin, je t'invite à consulter [notre site officiel](https://xn--modle3d-4xa.my.canva.site/) pour découvrir nos ressources !"

        st.markdown(answer)
        st.session_state.messages.append({"role": "assistant", "content": answer})
