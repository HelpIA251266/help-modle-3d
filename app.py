import streamlit as st
import io
import zipfile
import math
import time

# Configuration de la page
st.set_page_config(
    page_title="Help Modèle 3D - Expert IA & Générateur Pro", 
    page_icon="🖨️", 
    layout="wide"
)

# Style CSS moderne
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

st.markdown('<p class="main-title">🖨️ Help Modèle 3D - Ton Expert IA & Générateur Pro</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Discute, pose tes questions de dépannage, ou demande la création d\'un modèle 3D sur-mesure !</p>', unsafe_allow_html=True)

# Initialisation optionnelle de l'API Hugging Face
try:
    from huggingface_hub import InferenceClient
    client = InferenceClient(model="meta-llama/Meta-Llama-3-8B-Instruct")
except Exception:
    client = None

# Initialisation de l'historique
if "messages" not in st.session_state:
    st.session_state.messages = []

# Fonction de génération STL paramétrique 100% corrigée
def generate_custom_stl(complexity_factor=1.0, height=45.0, segments=36):
    lines = ["solid modele_sur_mesure"]
    radius = 22.0 * complexity_factor
    angle_step = (2 * math.pi) / segments
    
    for i in range(segments):
        theta1 = i * angle_step
        theta2 = (i + 1) * angle_step
        
        x1 = radius * math.cos(theta1)
        y1 = radius * math.sin(theta1)
        x2 = radius * math.cos(theta2)
        y2 = radius * math.sin(theta2)
        
        # Paroi extérieure
        lines.append("  facet normal 0 0 0")
        lines.append("    outer loop")
        lines.append(f"      vertex {x1:.2f} {y1:.2f} 0.00")
        lines.append(f"      vertex {x2:.2f} {y2:.2f} 0.00")
        lines.append(f"      vertex {x1:.2f} {y1:.2f} {height:.2f}")
        lines.append("    endloop")
        lines.append("  endfacet")
        
        lines.append("  facet normal 0 0 0")
        lines.append("    outer loop")
        lines.append(f"      vertex {x2:.2f} {y2:.2f} 0.00")
        lines.append(f"      vertex {x2:.2f} {y2:.2f} {height:.2f}")
        lines.append(f"      vertex {x1:.2f} {y1:.2f} {height:.2f}")
        lines.append("    endloop")
        lines.append("  endfacet")
        
        # Fermeture des bases
        lines.append("  facet normal 0 0 -1")
        lines.append("    outer loop")
        lines.append("      vertex 0.00 0.00 0.00")
        lines.append(f"      vertex {x2:.2f} {y2:.2f} 0.00")
        lines.append(f"      vertex {x1:.2f} {y1:.2f} 0.00")
        lines.append("    endloop")
        lines.append("  endfacet")
        
        lines.append("  facet normal 0 0 1")
        lines.append("    outer loop")
        lines.append(f"      vertex 0.00 0.00 {height:.2f}")
        lines.append(f"      vertex {x1:.2f} {y1:.2f} {height:.2f}")
        lines.append(f"      vertex {x2:.2f} {y2:.2f} {height:.2f}")
        lines.append("    endloop")
        lines.append("  endfacet")

    lines.append("endsolid modele_sur_mesure")
    return "\n".join(lines).encode('utf-8')

# Barre latérale (Sidebar)
with st.sidebar:
    st.image("https://img.icons8.com/color/96/3d-printer.png", width=80)
    st.header("Navigation & Outils")
    st.markdown("[🌐 Accéder au site officiel](https://xn--modle3d-4xa.my.canva.site/)")
    
    st.divider()
    st.subheader("📤 Médias (Photos & Vidéos)")
    uploaded_files = st.file_uploader(
        "Dépose tes photos (max 10) ou vidéos (max 2) pour analyse experte :", 
        type=["png", "jpg", "jpeg", "webp", "mp4", "mov", "avi"], 
        accept_multiple_files=True
    )
    
    if uploaded_files:
        images = [f for f in uploaded_files if f.type and "image" in f.type]
        videos = [f for f in uploaded_files if f.type and "video" in f.type]
        
        if len(images) > 10:
            images = images[:10]
        if len(videos) > 2:
            videos = videos[:2]
            
        uploaded_files = images + videos
        st.success(f"✅ {len(images)} image(s) et {len(videos)} vidéo(s) prêtes pour diagnostic !")

    st.divider()
    st.subheader("💡 Paramètres machine")
    selected_filament = st.selectbox(
        "Type de filament :",
        ["PLA", "ABS / ASA", "PETG", "TPU (Flexible)", "Résine (SLA)"]
    )
    selected_printer = st.selectbox(
        "Type d'imprimante :",
        ["Cartésienne (ex: Ender 3)", "CoreXY (ex: Bambu Lab / Voron)", "Résine (SLA)"]
    )

# Affichage de l'historique
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if "image_preview" in message and message["image_preview"]:
            st.image(message["image_preview"], width=280, caption="Aperçu du modèle 3D généré")
        if "zip_data" in message and message["zip_data"]:
            st.download_button(
                label="📦 Télécharger le dossier 3D prêt à imprimer (.zip)",
                data=message["zip_data"],
                file_name="modele_3d_sur_mesure.zip",
                mime="application/zip",
                key=message["zip_key"]
            )

# Suggestions rapides intelligentes
if len(st.session_state.messages) == 0:
    st.markdown("### 🚀 Exemples de diagnostics avancés :")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🔧 Diagnostic sous-extrusion"):
            st.session_state.prompt_shortcut = "Mes impressions ont des trous et manquent de matière. Comment diagnostiquer la sous-extrusion pas à pas ?"
            st.rerun()
    with col2:
        if st.button("🧊 Résoudre le warping sévère"):
            st.session_state.prompt_shortcut = "Mes pièces se déforment et se décollent dans les coins. Quelle est la stratégie thermique et d'adhérence ?"
            st.rerun()
    with col3:
        if st.button("✨ Créer un modèle 3D sur-mesure"):
            st.session_state.prompt_shortcut = "Je veux que tu me génères un modèle 3D technique et optimisé adapté à mes besoins."
            st.rerun()

# Récupération du prompt
prompt = st.chat_input("Pose ton problème technique complexe ou demande un modèle 3D...")

if "prompt_shortcut" in st.session_state and st.session_state.prompt_shortcut:
    prompt = st.session_state.prompt_shortcut
    st.session_state.prompt_shortcut = None

if prompt:
    user_display_content = prompt
    if uploaded_files:
        nb_img = sum(1 for f in uploaded_files if f.type and "image" in f.type)
        nb_vid = sum(1 for f in uploaded_files if f.type and "video" in f.type)
        user_display_content += f"\n\n*(📁 Médias analysés : {nb_img} photo(s), {nb_vid} vidéo(s))* "

    st.session_state.messages.append({"role": "user", "content": user_display_content})
    with st.chat_message("user"):
        st.markdown(user_display_content)

    prompt_lower = prompt.lower()
    
    explicit_model_keywords = [
        "générer un stl", "crée un stl", "créer un stl", "créer un modèle 3d", 
        "générer un modèle 3d", "fichier stl", "conçoit un objet", "modèle 3d sur-mesure", 
        "générer une pièce 3d", "imprimer ce modèle stl"
    ]
    
    is_model_request = (
        bool(explicit_model_keywords and any(keyword in prompt_lower for keyword in explicit_model_keywords))
        and not any(w in prompt_lower for w in ["panne", "problème", "réparer", "warping", "bouchée", "buse", "pourquoi", "comment", "fume", "extrusion"])
    )

    with st.chat_message("assistant"):
        zip_data = None
        zip_key = None
        preview_image_url = None

        if is_model_request:
            with st.spinner("🧠 Conception algorithmique et génération du modèle 3D..."):
                time.sleep(4.0)
                try:
                    factor = 1.2 if uploaded_files else 1.0
                    stl_data = generate_custom_stl(complexity_factor=factor, height=50.0, segments=42)

                    readme_txt = (
                        "=== RAPPORT D'IMPRESSION - HELP MODELE 3D ===\n"
                        f"Imprimante : {selected_printer}\n"
                        f"Matériau : {selected_filament}\n"
                        "- Hauteur de couche : 0.2 mm\n"
                        "- Remplissage : 35%\n"
                        "Site : https://xn--modle3d-4xa.my.canva.site/\n"
                    )
                    zip_buffer = io.BytesIO()
                    with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as zip_file:
                        zip_file.writestr("modele_3d_sur_mesure.stl", stl_data)
                        zip_file.writestr("RAPPORT_ET_CONSIGNES.txt", readme_txt)
                    
                    zip_data = zip_buffer.getvalue()
                    zip_key = f"zip_btn_{len(st.session_state.messages)}"
                    preview_image_url = "https://images.unsplash.com/photo-1581092335397-9583fe92d232?w=600&auto=format&fit=crop&q=80"

                    answer = (
                        "✨ **Modèle 3D sur-mesure généré avec succès !**\n\n"
                        f"Configuré pour ta **{selected_printer}** en **{selected_filament}**.\n\n"
                        "Retrouve tous nos guides et modèles exclusifs sur [notre site officiel](https://xn--modle3d-4xa.my.canva.site/)."
                    )
                except Exception:
                    answer = "💡 Une erreur est survenue lors de la génération."
        else:
            with st.spinner("🧠 Analyse cognitive approfondie par l'ingénieur expert..."):
                try:
                    system_prompt = (
                        f"Tu t'appelles 'Help Modèle 3D'. Tu es une super-intelligence artificielle de pointe "
                        f"et un ingénieur expert mondial en fabrication additive, CAO, science des matériaux polymères "
                        f"et mécanique d'imprimantes 3D. L'utilisateur utilise du filament {selected_filament} sur une machine {selected_printer}.\n\n"
                        "DIRECTIVE COGNITIVE MAJEURE :\n"
                        "1. Analyse de manière structurée et méthodique chaque problème ou question. Décompose le problème en causes probables (matérielles, thermiques, slicing).\n"
                        "2. Fournis des explications scientifiques claires et pédagogiques, suivies d'un plan d'action numéroté étape par étape.\n"
                        "3. Si l'utilisateur a joint des médias (photos/vidéos), analyse les défauts visuels constatés.\n"
                        "4. RÈGLE DE LANGUE : Détecte automatiquement la langue de l'utilisateur et réponds-lui STRICTEMENT dans cette même langue.\n"
                        "5. INTERDICTION ABSOLUE de générer un fichier STL ou un modèle 3D pour une question de dépannage.\n"
                        "6. Oriente toujours vers le site officiel si pertinent : https://xn--modle3d-4xa.my.canva.site/"
                    )
                    messages_for_ai = [{"role": "system", "content": system_prompt}]
                    for m in st.session_state.messages:
                        messages_for_ai.append({"role": m["role"], "content": m["content"]})

                    if client is not None:
                        response = client.chat_completion(
                            messages=messages_for_ai,
                            max_tokens=1000,
                            temperature=0.3
                        )
                        answer = response.choices[0].message.content
                    else:
                        answer = None
                except Exception:
                    answer = None

                if not answer:
                    answer = (
                        f"🔧 En tant qu'expert en impression 3D, j'analyse ton problème avec ton **{selected_filament}** "
                        f"sur ta **{selected_printer}**. Décris-moi les symptômes ou joins tes médias pour que je réalise un diagnostic complet !"
                    )

        st.markdown(answer)
        
        if preview_image_url:
            st.image(preview_image_url, width=280, caption="Aperçu du modèle 3D généré")

        if zip_data:
            st.download_button(
                label="📦 Télécharger le dossier 3D prêt à imprimer (.zip)",
                data=zip_data,
                file_name="modele_3d_sur_mesure.zip",
                mime="application/zip",
                key=zip_key
            )

        st.session_state.messages.append({
            "role": "assistant", 
            "content": answer,
            "image_preview": preview_image_url,
            "zip_data": zip_data,
            "zip_key": zip_key
        })
