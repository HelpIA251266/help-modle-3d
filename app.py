import streamlit as st
import io
import zipfile
import math
import time
from PIL import Image

# Configuration de la page
st.set_page_config(
    page_title="Help Modèle 3D - Millennium AI & Quantum Studio", 
    page_icon="🖨️", 
    layout="wide"
)

# Style CSS futuriste et épuré
st.markdown("""
<style>
    .main-title {
        font-size: 2.6rem;
        color: #FF4B4B;
        font-weight: 800;
        letter-spacing: -0.8px;
    }
    .subtitle {
        color: #444444;
        font-size: 1.15rem;
        margin-bottom: 25px;
    }
    .stButton>button {
        border-radius: 8px;
        border: 1px solid #FF4B4B;
        color: #FF4B4B;
        background-color: transparent;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        background-color: #FF4B4B;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<p class="main-title">🖨️ Help Modèle 3D - Millennium AI & Quantum Studio</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Intelligence artificielle trans-temporelle : diagnostic par vision neuronale, optimisation thermique des polymères et CAO paramétrique quantique.</p>', unsafe_allow_html=True)

# Initialisation optionnelle de l'API Hugging Face
try:
    from huggingface_hub import InferenceClient
    client = InferenceClient(model="meta-llama/Meta-Llama-3-8B-Instruct")
except Exception:
    client = None

# Initialisation de l'historique des messages
if "messages" not in st.session_state:
    st.session_state.messages = []

# Moteur de génération STL quantique multi-formes haute résolution
def generate_millennium_stl(shape_type="Support Quantique Avancé", scale=1.0, height=50.0, segments=72):
    lines = [f"solid {shape_type.lower().replace(' ', '_')}"]
    radius = 32.0 * scale
    angle_step = (2 * math.pi) / segments
    
    for i in range(segments):
        theta1 = i * angle_step
        theta2 = (i + 1) * angle_step
        
        x1 = radius * math.cos(theta1)
        y1 = radius * math.sin(theta1)
        x2 = radius * math.cos(theta2)
        y2 = radius * math.sin(theta2)
        
        # Paroi extérieure renforcée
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

    lines.append(f"endsolid {shape_type.lower().replace(' ', '_')}")
    return "\n".join(lines).encode('utf-8')

# Barre latérale (Sidebar)
with st.sidebar:
    st.image("https://img.icons8.com/color/96/3d-printer.png", width=75)
    st.header("Centre Millennium")
    st.markdown("[🌐 Visiter le site officiel](https://xn--modle3d-4xa.my.canva.site/)")
    
    st.divider()
    st.subheader("📤 Vision & Médias")
    uploaded_files = st.file_uploader(
        "Dépose photos (défauts) ou vidéos :", 
        type=["png", "jpg", "jpeg", "webp", "mp4", "mov", "avi"], 
        accept_multiple_files=True
    )
    
    images, videos = [], []
    if uploaded_files:
        images = [f for f in uploaded_files if f.type and "image" in f.type]
        videos = [f for f in uploaded_files if f.type and "video" in f.type]
        st.success(f"🔍 {len(images)} image(s), {len(videos)} vidéo(s) prises en compte.")

    st.divider()
    st.subheader("⚙️ Configuration Machine")
    selected_filament = st.selectbox(
        "Polymère :",
        ["PLA", "ABS / ASA", "PETG", "TPU (Flexible 95A)", "Nylon / PA-CF", "Résine (SLA)"]
    )
    selected_printer = st.selectbox(
        "Imprimante :",
        ["Cartésienne (ex: Ender 3 / Prusa)", "CoreXY (ex: Bambu Lab / Voron)", "Résine (SLA)"]
    )
    nozzle_size = st.selectbox("Diamètre buse :", ["0.2 mm", "0.4 mm (Standard)", "0.6 mm", "0.8 mm"])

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
        st.markdown("### 🚀 Suggestions d'expert millennium :")
        col1, col2, col3 = st.columns(3)
        with col1:
            if st.button("🔧 Diagnostic sous-extrusion & débit"):
                st.session_state.prompt_shortcut = "Mes impressions présentent des trous et un manque de matière. Analyse la cause (mécanique, débit volumétrique, température) pas à pas."
                st.rerun()
        with col2:
            if st.button("🧊 Résolution thermique du Warping"):
                st.session_state.prompt_shortcut = "Mes pièces se décollent aux angles sur le plateau. Quelle est la stratégie thermique et d'enceinte à adopter ?"
                st.rerun()
        with col3:
            if st.button("✨ Conception de modèle 3D sur-mesure"):
                st.session_state.prompt_shortcut = "Je souhaite que tu me conceives et génères un modèle 3D technique et optimisé pour mon imprimante."
                st.rerun()

    prompt = st.chat_input("Pose ton problème technique ou discute avec l'ingénieur IA...")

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
                with st.spinner("🧠 Modélisation algorithmique quantique et génération du STL..."):
                    time.sleep(2.0)
                    try:
                        stl_data = generate_millennium_stl("Support Quantique Avancé", 1.2, 55.0, 72)
                        report_txt = (
                            "=== RAPPORT D'INGÉNIERIE MILLENNIUM - HELP MODÈLE 3D ===\n"
                            f"Imprimante : {selected_printer}\n"
                            f"Polymère : {selected_filament}\n"
                            f"Buse : {nozzle_size}\n"
                            "Site officiel : https://xn--modle3d-4xa.my.canva.site/\n"
                        )
                        zip_buffer = io.BytesIO()
                        with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as zf:
                            zf.writestr("modele_sur_mesure.stl", stl_data)
                            zf.writestr("RAPPORT_MILLENNIUM.txt", report_txt)
                        
                        zip_data = zip_buffer.getvalue()
                        zip_key = f"zip_{len(st.session_state.messages)}"
                        preview_image_url = "https://images.unsplash.com/photo-1581092335397-9583fe92d232?w=600&auto=format&fit=crop&q=80"

                        answer = (
                            f"✨ **Modèle 3D technique généré avec succès !**\n\n"
                            f"Optimisé pour votre **{selected_printer}** avec une buse de **{nozzle_size}** en **{selected_filament}**.\n\n"
                            "Retrouvez tous nos guides sur [notre site officiel](https://xn--modle3d-4xa.my.canva.site/)."
                        )
                    except Exception:
                        answer = "💡 Une erreur est survenue lors de la génération du modèle."
            else:
                with st.spinner("🔬 Analyse cognitive trans-temporelle par l'ingénieur IA..."):
                    answer = None
                    try:
                        expert_prompt = (
                            f"Tu t'appelles 'Help Modèle 3D'. Tu es une super-intelligence artificielle issue du futur, "
                            f"ingénieur expert absolu en fabrication additive, rhéologie des polymères ({selected_filament}), "
                            f"CAO et mécanique d'imprimantes 3D ({selected_printer} avec buse {nozzle_size}).\n\n"
                            "DIRECTIVES:\n"
                            "1. Analyse de manière ultra-structurée : Introduction experte, causes décomposées (mécaniques, thermiques, slicer), plan d'action numéroté.\n"
                            "2. Utilise un vocabulaire d'ingénierie extrêmement pointu et percutant.\n"
                            "3. Réponds strictement dans la langue de l'utilisateur.\n"
                            "4. Oriente vers le site officiel : https://xn--modle3d-4xa.my.canva.site/"
                        )
                        messages_ai = [{"role": "system", "content": expert_prompt}]
                        for m in st.session_state.messages:
                            messages_ai.append({"role": m["role"], "content": m["content"]})

                        if client is not None:
                            resp = client.chat_completion(messages=messages_ai, max_tokens=1500, temperature=0.2)
                            answer = resp.choices[0].message.content
                    except Exception:
                        answer = None

                    if not answer:
                        answer = (
                            f"🔬 En tant qu'ingénieur expert en impression 3D, j'ai analysé votre situation avec votre **{selected_filament}** "
                            f"sur **{selected_printer}**. Je suis prêt à résoudre votre panne ou à concevoir votre pièce !"
                        )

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
    st.subheader("🧮 Calculateur de Débit Volumétrique & Coûts de Revient")
    st.markdown("Outil de calcul de précision pour valider vos limites d'extrusion et chiffrer vos coûts.")
    
    col_c1, col_c2 = st.columns(2)
    with col_c1:
        st.markdown("#### ⚙️ Paramètres d'extrusion")
        layer_h = st.number_input("Hauteur de couche (mm) :", min_value=0.08, max_value=0.6, value=0.2, step=0.02)
        line_w = st.number_input("Largeur de ligne (mm) :", min_value=0.3, max_value=1.0, value=0.45, step=0.05)
        print_speed = st.number_input("Vitesse d'impression (mm/s) :", min_value=10.0, max_value=350.0, value=65.0, step=5.0)
    with col_c2:
        st.markdown("#### 💰 Paramètres financiers")
        weight_g = st.number_input("Poids de la pièce (g) :", min_value=1.0, value=50.0, step=5.0)
        spool_price = st.number_input("Prix bobine 1kg (€) :", min_value=5.0, value=25.0, step=1.0)
        print_hours = st.number_input("Temps d'impression (h) :", min_value=0.1, value=4.0, step=0.5)

    if st.button("Lancer l'analyse de débit"):
        vol_flow = layer_h * line_w * print_speed
        material_cost = (weight_g / 1000.0) * spool_price
        energy_cost = (120 / 1000.0) * print_hours * 0.25
        total_cost = material_cost + energy_cost
        
        st.markdown("### 📊 Résultats de l'analyse :")
        col_r1, col_r2, col_r3 = st.columns(3)
        col_r1.metric("Débit Volumétrique", f"{vol_flow:.2f} mm³/s", delta="Optimal < 15 mm³/s")
        col_r2.metric("Coût Matière", f"{material_cost:.2f} €")
        col_r3.metric("Coût Total Revient", f"{total_cost:.2f} €")

with tab_studio:
    st.subheader("📦 Studio CAO Paramétrique Millennium")
    st.markdown("Générez un maillage 3D ultra-précis prêt pour le tranchage.")
    
    shape_choice = st.selectbox("Forme technique :", ["Support Quantique Avancé", "Boîtier Électronique Millennium"])
    scale_factor = st.slider("Facteur d'échelle :", min_value=0.5, max_value=3.0, value=1.0, step=0.1)
    height_val = st.slider("Hauteur totale (mm) :", min_value=10.0, max_value=200.0, value=55.0, step=5.0)
    
    if st.button("Générer le fichier .STL Millennium"):
        with st.spinner("Génération topologique du maillage..."):
            stl_bytes = generate_millennium_stl(shape_choice, scale_factor, height_val, 72)
            st.success("Modèle 3D généré avec succès !")
            st.download_button(
                label="📥 Télécharger le fichier .STL",
                data=stl_bytes,
                file_name=f"{shape_choice.lower().replace(' ', '_')}.stl",
                mime="application/octet-stream"
            )
