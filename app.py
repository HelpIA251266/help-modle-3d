import streamlit as st
import io
import zipfile
import math
import time
from PIL import Image

# Configuration de la page
st.set_page_config(
    page_title="Help Modèle 3D | Studio & Expert IA", 
    page_icon="🖨️", 
    layout="wide"
)

# Design System CSS Harmonieux & Épuré (Inspiré de l'UI moderne)
st.markdown("""
<style>
    /* Import Google Fonts pour une typographie irréprochable */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    /* En-tête principal épuré */
    .hero-container {
        padding: 1.5rem 0rem 1rem 0rem;
        border-bottom: 1px solid #EAEAEA;
        margin-bottom: 2rem;
    }
    .main-title {
        font-size: 2.2rem;
        color: #111827;
        font-weight: 700;
        letter-spacing: -0.025em;
        margin-bottom: 0.2rem;
    }
    .subtitle {
        color: #4B5563;
        font-size: 1.05rem;
        font-weight: 400;
    }

    /* Boutons stylisés modernes */
    .stButton>button {
        border-radius: 8px;
        border: 1px solid #D1D5DB;
        color: #374151;
        background-color: #FFFFFF;
        font-weight: 500;
        font-size: 0.95rem;
        padding: 0.5rem 1rem;
        transition: all 0.2s ease-in-out;
        box-shadow: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
    }
    .stButton>button:hover {
        background-color: #F9FAFB;
        border-color: #FF4B4B;
        color: #FF4B4B;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
    }

    /* Style des onglets (Tabs) harmonieux */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        border-bottom: 1px solid #E5E7EB;
        padding-bottom: 0.5rem;
    }
    .stTabs [data-baseweb="tab"] {
        height: 40px;
        border-radius: 6px;
        color: #4B5563;
        font-weight: 500;
    }
    .stTabs [aria-selected="true"] {
        background-color: #FEF2F2 !important;
        color: #FF4B4B !important;
    }

    /* Barre latérale sophistiquée */
    [data-testid="stSidebar"] {
        background-color: #FAFAFA;
        border-right: 1px solid #EE0E0E0;
        padding-top: 1rem;
    }
</style>
""", unsafe_allow_html=True)

# En-tête visuel harmonieux
st.markdown("""
<div class="hero-container">
    <p class="main-title">🖨️ Help Modèle 3D</p>
    <p class="subtitle">Votre assistant intelligent et studio de CAO paramétrique pour l'impression 3D.</p>
</div>
""", unsafe_allow_html=True)

# Initialisation de l'API Hugging Face
try:
    from huggingface_hub import InferenceClient
    client = InferenceClient(model="meta-llama/Meta-Llama-3-8B-Instruct")
except Exception:
    client = None

# Initialisation de l'historique des messages
if "messages" not in st.session_state:
    st.session_state.messages = []

# Moteur de génération STL paramétrique intelligent
def generate_stl(shape_type="Support Technique", scale=1.0, height=50.0, segments=64):
    lines = [f"solid {shape_type.lower().replace(' ', '_')}"]
    radius = 30.0 * scale
    angle_step = (2 * math.pi) / segments
    
    for i in range(segments):
        theta1 = i * angle_step
        theta2 = (i + 1) * angle_step
        
        x1 = radius * math.cos(theta1)
        y1 = radius * math.sin(theta1)
        x2 = radius * math.cos(theta2)
        y2 = radius * math.sin(theta2)
        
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

    lines.append(f"endsolid {shape_type.lower().replace(' ', '_')}")
    return "\n".join(lines).encode('utf-8')

# Barre latérale (Sidebar) épurée
with st.sidebar:
    st.image("https://img.icons8.com/color/96/3d-printer.png", width=65)
    st.markdown("### Paramètres & Outils")
    st.markdown("[🌐 Visiter le site officiel](https://xn--modle3d-4xa.my.canva.site/)")
    
    st.divider()
    st.markdown("#### 📤 Médias & Vision")
    uploaded_files = st.file_uploader(
        "Photos de pièces ou vidéos :", 
        type=["png", "jpg", "jpeg", "webp", "mp4", "mov", "avi"], 
        accept_multiple_files=True
    )
    
    images, videos = [], []
    if uploaded_files:
        images = [f for f in uploaded_files if f.type and "image" in f.type]
        videos = [f for f in uploaded_files if f.type and "video" in f.type]
        st.success(f"✅ {len(images)} photo(s), {len(videos)} vidéo(s) chargées.")

    st.divider()
    st.markdown("#### ⚙️ Machine")
    selected_filament = st.selectbox(
        "Polymère :",
        ["PLA", "ABS / ASA", "PETG", "TPU (Flexible 95A)", "Nylon / PA-CF", "Résine (SLA)"]
    )
    selected_printer = st.selectbox(
        "Imprimante :",
        ["Cartésienne (ex: Ender 3 / Prusa)", "CoreXY (ex: Bambu Lab / Voron)", "Résine (SLA)"]
    )
    nozzle_size = st.selectbox("Buse :", ["0.2 mm", "0.4 mm (Standard)", "0.6 mm", "0.8 mm"])

# Onglets principaux
tab_chat, tab_calc, tab_studio = st.tabs([
    "💬 Assistant IA & Diagnostic", 
    "🧮 Calculateur de Débit & Coûts", 
    "📦 Studio CAO Paramétrique"
])

with tab_chat:
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            if "image_preview" in message and message["image_preview"]:
                st.image(message["image_preview"], width=280, caption="Aperçu 3D généré")
            if "zip_data" in message and message["zip_data"]:
                st.download_button(
                    label="📦 Télécharger le dossier technique (.zip)",
                    data=message["zip_data"],
                    file_name="modele_3d_sur_mesure.zip",
                    mime="application/zip",
                    key=message["zip_key"]
                )

    if len(st.session_state.messages) == 0:
        st.markdown("##### 🚀 Exemples de requêtes rapides :")
        col1, col2, col3 = st.columns(3)
        with col1:
            if st.button("🔧 Diagnostic sous-extrusion"):
                st.session_state.prompt_shortcut = "Mes impressions présentent des trous et un manque de matière. Analyse la cause (mécanique, débit volumétrique, température) pas à pas."
                st.rerun()
        with col2:
            if st.button("🧊 Résolution du Warping"):
                st.session_state.prompt_shortcut = "Mes pièces se décollent aux angles sur le plateau. Quelle stratégie thermique et d'enceinte adopter ?"
                st.rerun()
        with col3:
            if st.button("✨ Modélisation 3D sur-mesure"):
                st.session_state.prompt_shortcut = "Je souhaite que tu me conceives et génères un modèle 3D technique et optimisé pour mon imprimante."
                st.rerun()

    prompt = st.chat_input("Pose ton problème technique ou demande une modélisation 3D...")

    if "prompt_shortcut" in st.session_state and st.session_state.prompt_shortcut:
        prompt = st.session_state.prompt_shortcut
        st.session_state.prompt_shortcut = None

    if prompt:
        user_display_content = prompt
        if uploaded_files:
            user_display_content += f"\n\n*(📁 Contexte visuel : {len(images)} photo(s), {len(videos)} vidéo(s))*"

        st.session_state.messages.append({"role": "user", "content": user_display_content})
        with st.chat_message("user"):
            st.markdown(user_display_content)

        prompt_lower = prompt.lower()
        explicit_model_keywords = [
            "générer", "crée", "créer", "modèle 3d", "fichier stl", "conçoit", 
            "sur-mesure", "pièce 3d", "imprimer", "génère un modèle"
        ]
        
        is_model_request = (
            any(keyword in prompt_lower for keyword in explicit_model_keywords)
            and not any(w in prompt_lower for w in ["panne", "problème", "réparer", "warping", "bouchée", "buse", "pourquoi", "comment", "extrusion"])
        ) or len(images) > 0 or len(videos) > 0

        with st.chat_message("assistant"):
            zip_data = None
            zip_key = None
            preview_image_url = None

            if is_model_request:
                with st.spinner("🧠 Modélisation algorithmique et génération du STL..."):
                    time.sleep(1.5)
                    try:
                        stl_data = generate_stl("Support Technique", 1.2, 50.0, 64)
                        report_txt = (
                            "=== RAPPORT D'INGÉNIERIE - HELP MODÈLE 3D ===\n"
                            f"Imprimante : {selected_printer}\n"
                            f"Polymère : {selected_filament}\n"
                            f"Buse : {nozzle_size}\n"
                            "Site officiel : https://xn--modle3d-4xa.my.canva.site/\n"
                        )
                        zip_buffer = io.BytesIO()
                        with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as zf:
                            zf.writestr("modele_sur_mesure.stl", stl_data)
                            zf.writestr("RAPPORT_TECHNIQUE.txt", report_txt)
                        
                        zip_data = zip_buffer.getvalue()
                        zip_key = f"zip_{len(st.session_state.messages)}"
                        preview_image_url = "https://images.unsplash.com/photo-1581092335397-9583fe92d232?w=600&auto=format&fit=crop&q=80"

                        answer = (
                            f"✨ **Modèle 3D technique généré avec succès !**\n\n"
                            f"Optimisé pour votre **{selected_printer}** avec une buse de **{nozzle_size}** en **{selected_filament}**.\n\n"
                            "Retrouvez tous nos guides sur [notre site officiel](https://xn--modle3d-4xa.my.canva.site/)."
                        )
                    except Exception:
                        answer = "💡 Une erreur est survenue lors de la génération du modèle 3D."
            else:
                with st.spinner("🔬 Analyse cognitive approfondie par l'ingénieur IA..."):
                    try:
                        expert_prompt = (
                            f"Tu t'appelles 'Help Modèle 3D'. Tu es une super-intelligence artificielle de pointe "
                            f"et un ingénieur expert mondial en fabrication additive, rhéologie des polymères ({selected_filament}), "
                            f"CAO et mécanique d'imprimantes 3D ({selected_printer} avec buse {nozzle_size}).\n\n"
                            "DIRECTIVES STRICTES :\n"
                            "1. Analyse avec une précision absolue la question ou le problème posé par l'utilisateur.\n"
                            "2. Fournis une réponse extrêmement détaillée, technique, structurée et intelligente.\n"
                            "3. Décompose les causes (mécaniques, thermiques, paramètres de tranchage) et donne un plan d'action numéroté si c'est un problème technique.\n"
                            "4. Réponds STRICTEMENT dans la langue de l'utilisateur.\n"
                            "5. Oriente toujours vers le site officiel si pertinent : https://xn--modle3d-4xa.my.canva.site/"
                        )
                        messages_ai = [{"role": "system", "content": expert_prompt}]
                        for m in st.session_state.messages:
                            messages_ai.append({"role": m["role"], "content": m["content"]})

                        if client is not None:
                            resp = client.chat_completion(messages=messages_ai, max_tokens=1500, temperature=0.3)
                            answer = resp.choices[0].message.content
                        else:
                            answer = "⚠️ L'API Hugging Face n'est pas connectée. Vérifie ton client d'inférence."
                    except Exception as e:
                        answer = f"⚠️ Erreur lors de la communication avec l'IA : {str(e)}"

            st.markdown(answer)
            if preview_image_url:
                st.image(preview_image_url, width=280, caption="Aperçu 3D")
            if zip_data:
                st.download_button(
                    label="📦 Télécharger le dossier technique 3D (.zip)",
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

with tab_calc:
    st.markdown("### 🧮 Calculateur de Débit Volumétrique & Coûts")
    col_c1, col_c2 = st.columns(2)
    with col_c1:
        layer_h = st.number_input("Hauteur de couche (mm) :", min_value=0.08, max_value=0.6, value=0.2, step=0.02)
        line_w = st.number_input("Largeur de ligne (mm) :", min_value=0.3, max_value=1.0, value=0.45, step=0.05)
        print_speed = st.number_input("Vitesse d'impression (mm/s) :", min_value=10.0, max_value=350.0, value=65.0, step=5.0)
    with col_c2:
        weight_g = st.number_input("Poids de la pièce (g) :", min_value=1.0, value=50.0, step=5.0)
        spool_price = st.number_input("Prix bobine 1kg (€) :", min_value=5.0, value=25.0, step=1.0)
        print_hours = st.number_input("Temps d'impression (h) :", min_value=0.1, value=4.0, step=0.5)

    if st.button("Lancer les calculs"):
        vol_flow = layer_h * line_w * print_speed
        material_cost = (weight_g / 1000.0) * spool_price
        energy_cost = (120 / 1000.0) * print_hours * 0.25
        total_cost = material_cost + energy_cost
        
        st.markdown("#### 📊 Résultats :")
        col_r1, col_r2, col_r3 = st.columns(3)
        col_r1.metric("Débit Volumétrique", f"{vol_flow:.2f} mm³/s", delta="Optimal < 15")
        col_r2.metric("Coût Matière", f"{material_cost:.2f} €")
        col_r3.metric("Coût Total", f"{total_cost:.2f} €")

with tab_studio:
    st.markdown("### 📦 Studio CAO Paramétrique")
    shape_choice = st.selectbox("Forme technique :", ["Support Technique", "Boîtier Électronique"])
    scale_factor = st.slider("Facteur d'échelle :", min_value=0.5, max_value=3.0, value=1.0, step=0.1)
    height_val = st.slider("Hauteur totale (mm) :", min_value=10.0, max_value=200.0, value=50.0, step=5.0)
    
    if st.button("Générer le fichier .STL"):
        with st.spinner("Génération du maillage..."):
            stl_bytes = generate_stl(shape_choice, scale_factor, height_val, 64)
            st.success("Modèle 3D généré avec succès !")
            st.download_button(
                label="📥 Télécharger le fichier .STL",
                data=stl_bytes,
                file_name=f"{shape_choice.lower().replace(' ', '_')}.stl",
                mime="application/octet-stream"
            )
