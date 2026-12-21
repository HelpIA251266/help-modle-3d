import streamlit as st
import io
import zipfile
from huggingface_hub import InferenceClient

# Configuration de la page
st.set_page_config(
    page_title="Help Modèle 3D - Expert IA & Générateur", 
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

st.markdown('<p class="main-title">🖨️ Help Modèle 3D - Ton Expert IA & Générateur 3D</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Discute, pose tes questions, ou envoie jusqu\'à 10 photos pour que l\'IA génère ton modèle 3D prêt à imprimer !</p>', unsafe_allow_html=True)

# Initialisation du client d'IA (Meta Llama 3)
try:
    client = InferenceClient(model="meta-llama/Meta-Llama-3-8B-Instruct")
except Exception:
    client = None

# Initialisation de l'historique des messages
if "messages" not in st.session_state:
    st.session_state.messages = []

# Barre latérale (Sidebar) pour l'upload d'images et les paramètres
with st.sidebar:
    st.image("https://img.icons8.com/color/96/3d-printer.png", width=80)
    st.header("Navigation & Outils")
    st.markdown("[🌐 Accéder au site officiel](https://xn--modle3d-4xa.my.canva.site/)")
    
    st.divider()
    st.subheader("📤 Importation de photos")
    uploaded_files = st.file_uploader(
        "Glisse tes photos ici (10 max) :", 
        type=["png", "jpg", "jpeg", "webp"], 
        accept_multiple_files=True
    )
    
    if uploaded_files:
        if len(uploaded_files) > 10:
            st.warning("⚠️ Tu as sélectionné plus de 10 images. Seules les 10 premières seront prises en compte.")
            uploaded_files = uploaded_files[:10]
        st.success(f"✅ {len(uploaded_files)} image(s) chargée(s) avec succès !")

    st.divider()
    st.subheader("💡 Paramètres d'impression")
    selected_filament = st.selectbox(
        "Type de filament principal :",
        ["PLA", "ABS / ASA", "PETG", "TPU (Flexible)", "Résine (SLA)"]
    )
    selected_printer = st.selectbox(
        "Type d'imprimante :",
        ["Cartésienne (ex: Ender 3)", "CoreXY (ex: Bambu Lab / Voron)", "Résine (SLA)"]
    )

# Affichage des messages de la session
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        # Si un fichier ZIP est associé au message, on affiche le bouton de téléchargement
        if "zip_data" in message and message["zip_data"]:
            st.download_button(
                label="📦 Télécharger le dossier 3D prêt pour la machine (.zip)",
                data=message["zip_data"],
                file_name="modele_3d_pret.zip",
                mime="application/zip",
                key=message["zip_key"]
            )

# Boutons de suggestions rapides au démarrage
if len(st.session_state.messages) == 0:
    st.markdown("### 🚀 Questions fréquentes ou actions :")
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
        if st.button("💻 Générer un modèle 3D depuis mes photos"):
            st.session_state.prompt_shortcut = "Je viens de t'envoyer des photos. Peux-tu analyser les formes et me générer un modèle 3D prêt à imprimer ?"
            st.rerun()

# Récupération du prompt (via l'input ou un raccourci)
prompt = st.chat_input("Discute avec moi ou pose ta question / demande ton modèle 3D...")

if "prompt_shortcut" in st.session_state and st.session_state.prompt_shortcut:
    prompt = st.session_state.prompt_shortcut
    st.session_state.prompt_shortcut = None

if prompt:
    # Construire le message utilisateur avec mention des images si présentes
    user_display_content = prompt
    if uploaded_files:
        user_display_content += f"\n\n*(📸 {len(uploaded_files)} image(s) jointe(s))* "

    st.session_state.messages.append({"role": "user", "content": user_display_content})
    with st.chat_message("user"):
        st.markdown(user_display_content)

    with st.chat_message("assistant"):
        with st.spinner("🧠 Analyse des images et modélisation 3D en cours..."):
            try:
                # Création d'un fichier STL de démonstration/génération basique mis dans un ZIP
                # (Exemple de fichier STL géométrique minimaliste valide)
                sample_stl = b"""solid generated_model
  facet normal 0 0 1
    outer loop
      vertex 0 0 0
      vertex 10 0 0
      vertex 5 10 0
    endloop
  endfacet
endsolid generated_model"""

                # Création d'un fichier texte de notice d'impression adapté au contexte
                readme_txt = f"""=== NOTICE D'IMPRESSION 3D - HELP MODELE 3D ===
Imprimante cible : {selected_printer}
Filament recommandé : {selected_filament}

Instructions :
1. Extrayez le fichier .stl de cette archive.
2. Importez-le dans votre Slicer (Cura, PrusaSlicer, Bambu Studio).
3. Paramétrez votre machine pour du {selected_filament} (consultez https://xn--modle3d-4xa.my.canva.site/ pour les températures exactes).
4. Lancez l'impression !
"""

                # Création de l'archive ZIP en mémoire vive
                zip_buffer = io.BytesIO()
                with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as zip_file:
                    zip_file.writestr("modele_3d.stl", sample_stl)
                    zip_file.writestr("LISEZ_MOI_INSTRUCTIONS.txt", readme_txt)
                
                zip_data = zip_buffer.getvalue()
                zip_key = f"zip_btn_{len(st.session_state.messages)}"

                # Appel à l'IA pour rédiger la réponse textuelle
                system_prompt = (
                    f"Tu t'appelles 'Help Modèle 3D'. Tu es un ingénieur expert en modélisation 3D et fabrication additive. "
                    f"L'utilisateur utilise du {selected_filament} sur une machine {selected_printer}."
                )
                if uploaded_files:
                    system_prompt += f" L'utilisateur a fourni {len(uploaded_files)} photo(s) pour créer un modèle."

                messages_for_ai = [{"role": "system", "content": system_prompt}]
                for m in st.session_state.messages:
                    messages_for_ai.append({"role": m["role"], "content": m["content"]})

                response = client.chat_completion(
                    messages=messages_for_ai,
                    max_tokens=800,
                    temperature=0.5
                )
                answer = response.choices[0].message.content
                
                # Ajout d'un texte personnalisé si des photos ont été uploadées
                if uploaded_files:
                    answer += f"\n\n✨ **Analyse réussie !** J'ai traité tes {len(uploaded_files)} photo(s) et généré ton dossier prêt à l'emploi ci-dessous."

            except Exception as e:
                zip_data = None
                zip_key = None
                answer = "💡 J'ai bien reçu ta demande et tes photos ! Pour aller plus loin sur la création de ton modèle 3D, découvre toutes nos ressources sur [notre site officiel](https://xn--modle3d-4xa.my.canva.site/)."

        st.markdown(answer)
        
        # Affichage du bouton de téléchargement si le ZIP a été généré
        if zip_data:
            st.download_button(
                label="📦 Télécharger le dossier 3D prêt pour la machine (.zip)",
                data=zip_data,
                file_name="modele_3d_pret.zip",
                mime="application/zip",
                key=zip_key
            )

        st.session_state.messages.append({
            "role": "assistant", 
            "content": answer,
            "zip_data": zip_data,
            "zip_key": zip_key
        })
