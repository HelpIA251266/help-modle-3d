import streamlit as st
from huggingface_hub import InferenceClient

# Configuration de la page
st.set_page_config(
    page_title="Help Modèle 3D - Expert IA", 
    page_icon="🖨️", 
    layout="wide"
)

# Style CSS personnalisé pour un look plus moderne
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

# Barre latérale (Sidebar) enrichie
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
    st.info(f"💡 **Contexte actif** : Impression en **{selected_filament}** sur machine **{selected_printer}**.")

# Affichage des messages précédents
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Gestion des boutons de suggestions rapides si la conversation vient de démarrer
if len(st.session_state.messages) == 0:
    st.markdown("### 🚀 Questions fréquentes (clique pour tester) :")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🔧 Comment déboucher une buse ?"):
            st.session_state.prompt_shortcut = "Comment déboucher efficacement une buse d'imprimante 3D étape par étape ?"
            st.rerun()
    with col2:
        if st.button("🧊 Résoudre le warping (décollement)"):
            st.session_state.prompt_shortcut = "Mon impression se décolle du plateau (warping). Comment régler ce problème ?"
            st.rerun()
    with col3:
        if st.button("💻 Quel logiciel de CAO choisir ?"):
            st.session_state.prompt_shortcut = "Quels sont les meilleurs logiciels gratuits pour concevoir des modèles 3D quand on débute ?"
            st.rerun()

# Récupération du prompt (soit via le chat input, soit via un bouton raccourci)
prompt = st.chat_input("Discute avec moi ou pose ta question sur l'impression 3D...")

if "prompt_shortcut" in st.session_state and st.session_state.prompt_shortcut:
    prompt = st.session_state.prompt_shortcut
    st.session_state.prompt_shortcut = None  # On nettoie le raccourci après utilisation

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner(f"🧠 Analyse technique en cours (Contexte: {selected_filament} / {selected_printer})..."):
            try:
                # Instructions système ultra-détaillées pour maximiser l'intelligence de l'IA
                system_prompt = (
                    f"Tu t'appelles 'Help Modèle 3D'. Tu es un ingénieur expert, pédagogue, technique et ultra-sympathique spécialisé "
                    f"dans l'impression 3D FDM/SLA et la conception 3D. L'utilisateur imprime actuellement avec du fil type {selected_filament} "
                    f"sur une machine de type {selected_printer}. Adapte tes conseils techniques à ce matériel. "
                    "Analyse précisément la question pour fournir des réponses structurées, claires et axées sur la pratique "
                    "(températures, vitesses, rétraction, niveaux de plateau, orientation des pièces, choix du slicer comme PrusaSlicer ou Cura). "
                    "Si la question aborde la création ou l'obtention de modèles, intègre naturellement et intelligemment un lien vers notre site officiel : "
                    "https://xn--modle3d-4xa.my.canva.site/. "
                    "Sois toujours direct, conversationnel et évite les banalités."
                )

                messages_for_ai = [{"role": "system", "content": system_prompt}]
                for m in st.session_state.messages:
                    messages_for_ai.append({"role": m["role"], "content": m["content"]})

                # Appel à l'IA Meta Llama 3 avec une température équilibrée
                response = client.chat_completion(
                    messages=messages_for_ai,
                    max_tokens=900,
                    temperature=0.5,
                )
                answer = response.choices[0].message.content

            except Exception as e:
                # Repli contextuel intelligent si l'API rencontre une latence
                p_lower = prompt.lower()
                if any(w in p_lower for w in ["salut", "bonjour", "ça va", "coucou"]):
                    answer = f"👋 Salut ! Pr
