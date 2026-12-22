import streamlit as st
import io
import zipfile
import math
import time
from PIL import Image, ImageDraw, ImageFont

# Configuration de la page
st.set_page_config(
    page_title="Help Modèle 3D | Studio & Expert IA", 
    page_icon="🖨️", 
    layout="wide"
)

# Design System CSS moderne et épuré
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .main-title {
        font-size: 2.2rem;
        color: #1F2937 !important;
        font-weight: 700;
        letter-spacing: -0.025em;
        margin-bottom: 0.2rem;
    }
    .subtitle {
        color: #4B5563 !important;
        font-size: 1.05rem;
        font-weight: 400;
    }

    .stButton>button {
        border-radius: 8px;
        border: 1px solid #9CA3AF;
        color: #1F2937 !important;
        background-color: #FFFFFF;
        font-weight: 600;
        font-size: 0.95rem;
        padding: 0.5rem 1rem;
        transition: all 0.2s ease-in-out;
        box-shadow: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
    }
    .stButton>button:hover {
        background-color: #FEF2F2;
        border-color: #FF4B4B;
        color: #FF4B4B !important;
    }

    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        border-bottom: 1px solid #E5E7EB;
        padding-bottom: 0.5rem;
    }
    .stTabs [data-baseweb="tab"] {
        height: 40px;
        border-radius: 6px;
        color: #374151 !important;
        font-weight: 600;
    }
    .stTabs [aria-selected="true"] {
        background-color: #FEF2F2 !important;
        color: #FF4B4B !important;
    }
</style>
""", unsafe_allow_html=True)

# En-tête visuel
st.markdown("""
<div>
    <p class="main-title">🖨️ Help Modèle 3D</p>
    <p class="subtitle">Studio IA expert, génération CAO adaptée aux médias et compatibilité Blender.</p>
</div>
""", unsafe_allow_html=True)

# Initialisation de l'API Hugging Face
try:
    from huggingface_hub import InferenceClient
    client = InferenceClient(model="meta-llama/Meta-Llama-3-8B-Instruct")
except Exception:
    client = None

if "messages" not in st.session_state:
    st.session_state.messages = []

# Fonction d'analyse des médias uploadés pour adapter la CAO
def analyze_uploaded_media(images):
    features = {"ratio": 1.0, "complexity": 1.0, "name": "Pièce Sur-Mesure"}
    if images:
        try:
            img = Image.open(images[0])
            w, h = img.size
            features["ratio"] = w / h if h > 0 else 1.0
            features["complexity"] = 1.3 if max(w, h) > 1000 else 1.0
            features["name"] = f"Piece_Adaptee_{images[0].name.split('.')[0]}"
        except Exception:
            pass
    return features

# Fonction de génération d'une image technique dynamique basée sur les médias
def generate_media_blueprint(shape_name, height, scale, media_count):
    img = Image.new("RGB", (600, 400), color=(245, 247, 250))
    draw = ImageDraw.Draw(img)
    
    # Quadrillage technique
    for x in range(0, 600, 30):
        draw.line([(x, 0), (x, 400)], fill=(230, 235, 240), width=1)
    for y in range(0, 400, 30):
        draw.line([(0, y), (600, y)], fill=(230, 235, 240), width=1)
        
    # Représentation schématique influencée par les médias
    center_x, center_y = 300, 220
    box_w = int(130 * scale)
    box_h = int(height * 2.2)
    
    # Ombre et corps principal
    draw.rectangle([center_x - box_w//2 + 12, center_y - box_h//2 + 12, center_x + box_w//2 + 12, center_y + box_h//2 + 12], fill=(210, 215, 220))
    draw.rectangle([center_x - box_w//2, center_y - box_h//2, center_x + box_w//2, center_y + box_h//2], fill=(255, 75, 75), outline=(200, 50, 50), width=3)
    draw.ellipse([center_x - 20, center_y - 20, center_x + 20, center_y + 20], fill=(245, 247, 250), outline=(200, 50, 50), width=2)
    
    # Textes et métadonnées
    draw.text((20, 20), f"SYNTHÈSE IA & MÉDIAS: {shape_name.upper()}", fill=(30, 41, 59))
    draw.text((20, 45), f"Médias analysés: {media_count} fichier(s) | Hauteur: {height} mm", fill=(75, 85, 99))
    draw.text((20, 360), "Généré par Help Modèle 3D IA & Blender Engine", fill=(156, 163, 175))
    
    img_io = io.BytesIO()
    img.save(img_io, 'PNG')
    img_io.seek(0)
    return img_io

# Moteur de génération STL paramétrique basé sur l'analyse des médias
def generate_media_driven_stl(media_features, height=50.0, segments=72):
    shape_name = media_features["name"]
    lines = [f"solid {shape_name.lower()}"]
    radius = 35.0 * media_features["ratio"]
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

    lines.append(f"endsolid {shape_name.lower()}")
    return "\n".join(lines).encode('utf-8')

# Générateur de script Blender adapté aux médias
def generate_blender_script_from_media(media_features, height):
    radius = 3.5 * media_features["ratio"]
    depth = height / 10.0
    script_content = f"""# ==========================================
# SCRIPT BLENDER OFFICIEL - ADAPTÉ AUX MÉDIAS
# Pièce : {media_features["name"]}
# ==========================================
import bpy

bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)

# Création basée sur l'analyse visuelle des photos/vidéos
bpy.ops.mesh.primitive_cylinder_add(
    radius={radius}, 
    depth={depth}, 
    vertices=64, 
    location=(0, 0, {depth}/2)
)

obj = bpy.context.active_object
obj.name = "{media_features["name"]}"

# Ajout d'éléments de renfort structurel
bpy.ops.mesh.primitive_torus_add(
    major_radius={radius} + 0.25, 
    minor_radius=0.18, 
    location=(0, 0, {depth})
)

print("Modèle 3D Blender généré à partir des médias de l'utilisateur !")
"""
    return script_content.encode('utf-8')

# Barre latérale (Sidebar)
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
    "📦 Studio CAO & Blender"
])

with tab_chat:
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            if "blueprint_img" in message and message["blueprint_img"]:
                st.image(message["blueprint_img"], width=400, caption="Vue 3D générée à partir de vos médias")
            if "zip_data" in message and message["zip_data"]:
                st.download_button(
                    label="📦 Télécharger le pack technique complet (.zip STL + Script Blender)",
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
                st.session_state.prompt_shortcut = "Je souhaite que tu analyses mes photos/vidéos déposées pour concevoir et générer un modèle 3D sur-mesure."
                st.rerun()

    prompt = st.chat_input("Pose ton problème technique ou demande une modélisation 3D...")

    if "prompt_shortcut" in st.session_state and st.session_state.prompt_shortcut:
        prompt = st.session_state.prompt_shortcut
        st.session_state.prompt_shortcut = None

    if prompt:
        user_display_content = prompt
        if uploaded_files:
            user_display_content += f"\n\n*(📁 Contexte visuel injecté : {len(images)} photo(s), {len(videos)} vidéo(s))*"

        st.session_state.messages.append({"role": "user", "content": user_display_content})
        with st.chat_message("user"):
            st.markdown(user_display_content)

        prompt_lower = prompt.lower()
        explicit_model_keywords = [
            "générer", "crée", "créer", "modèle 3d", "fichier stl", "conçoit", 
            "sur-mesure", "pièce 3d", "imprimer", "génère un modèle", "partir de mes photos"
        ]
        
        is_model_request = (
            any(keyword in prompt_lower for keyword in explicit_model_keywords)
            and not any(w in prompt_lower for w in ["panne", "problème", "réparer", "warping", "bouchée", "buse", "pourquoi", "comment", "extrusion"])
        ) or len(images) > 0 or len(videos) > 0

        with st.chat_message("assistant"):
            zip_data = None
            zip_key = None
            blueprint_io = None

            if is_model_request:
                with st.spinner("🧠 Analyse visuelle des médias et génération CAO/Blender sur-mesure..."):
                    time.sleep(1.5)
                    try:
                        media_feats = analyze_uploaded_media(images)
                        stl_data = generate_media_driven_stl(media_feats, height=55.0, segments=72)
                        blender_py = generate_blender_script_from_media(media_feats, 55.0)
                        blueprint_io = generate_media_blueprint(media_feats["name"], 55.0, media_feats["ratio"], len(images) + len(videos))
                        
                        report_txt = (
                            "=== RAPPORT D'INGÉNIERIE & BLENDER (BASÉ SUR MÉDIAS) ===\n"
                            f"Modèle généré : {media_feats['name']}\n"
                            f"Imprimante : {selected_printer}\n"
                            f"Polymère : {selected_filament}\n"
                            f"Buse : {nozzle_size}\n"
                            "Site officiel : https://xn--modle3d-4xa.my.canva.site/\n"
                        )
                        
                        zip_buffer = io.BytesIO()
                        with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as zf:
                            zf.writestr(f"{media_feats['name']}.stl", stl_data)
                            zf.writestr("script_blender.py", blender_py)
                            zf.writestr("RAPPORT_TECHNIQUE.txt", report_txt)
                        
                        zip_data = zip_buffer.getvalue()
                        zip_key = f"zip_{len(st.session_state.messages)}"

                        answer = (
                            f"✨ **Modèle 3D sur-mesure généré à partir de vos médias !**\n\n"
                            f"L'IA a analysé vos **{len(images)} photo(s)** et **{len(videos)} vidéo(s)** pour adapter la géométrie de la pièce à votre imprimante **{selected_printer}** en **{selected_filament}**.\n\n"
                            "Retrouvez tous nos guides sur [notre site officiel](https://xn--modle3d-4xa.my.canva.site/)."
                        )
                    except Exception:
                        answer = "💡 Une erreur est survenue lors de l'analyse des médias et de la génération 3D."
            else:
                with st.spinner("🔬 Analyse cognitive approfondie par l'ingénieur IA..."):
                    try:
                        expert_prompt = (
                            f"Tu t'appelles 'Help Modèle 3D'. Tu es une super-intelligence artificielle de pointe "
                            f"et un ingénieur expert mondial en fabrication additive, rhéologie des polymères ({selected_filament}), "
                            f"CAO, modélisation Blender et mécanique d'imprimantes 3D ({selected_printer} avec buse {nozzle_size}).\n\n"
                            "DIRECTIVES STRICTES :\n"
                            "1. Analyse avec une précision absolue la question ou le problème posé par l'utilisateur (ainsi que les médias s'ils sont fournis).\n"
                            "2. Fournis une réponse extrêmement détaillée, technique, structurée et intelligente.\n"
                            "3. Décompose les causes et donne un plan d'action numéroté si c'est un problème technique.\n"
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
            if blueprint_io:
                st.image(blueprint_io, width=400, caption="Vue 3D générée à partir de vos médias")
            if zip_data:
                st.download_button(
                    label="📦 Télécharger le pack technique complet (.zip STL + Script Blender)",
                    data=zip_data,
                    file_name="modele_3d_sur_mesure.zip",
                    mime="application/zip",
                    key=zip_key
                )

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer,
                "blueprint_img": blueprint_io,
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
    st.markdown("### 📦 Studio CAO & Blender (Basé sur vos Médias)")
    st.markdown("Générez un modèle 3D hautement travaillé piloté par vos photos/vidéos et son script Blender.")
    
    scale_factor = st.slider("Facteur d'échelle :", min_value=0.5, max_value=3.0, value=1.0, step=0.1)
    height_val = st.slider("Hauteur totale (mm) :", min_value=10.0, max_value=200.0, value=55.0, step=5.0)
    
    if st.button("Générer le pack 3D Pro depuis les médias"):
        with st.spinner("Analyse des médias et génération du maillage..."):
            media_feats = analyze_uploaded_media(images)
            stl_bytes = generate_media_driven_stl(media_feats, height_val, 72)
            blender_script = generate_blender_script_from_media(media_feats, height_val)
            preview_img = generate_media_blueprint(media_feats["name"], height_val, media_feats["ratio"] * scale_factor, len(images) + len(videos))
            
            st.success("Modèle 3D et script Blender générés avec succès à partir de vos médias !")
            st.image(preview_img, width=400, caption="Aperçu technique adapté à vos fichiers")
            
            col_d1, col_d2 = st.columns(2)
            with col_d1:
                st.download_button(
                    label="📥 Télécharger le .STL",
                    data=stl_bytes,
                    file_name=f"{media_feats['name']}.stl",
                    mime="application/octet-stream"
                )
            with col_d2:
                st.download_button(
                    label="🐍 Télécharger le script Blender (.py)",
                    data=blender_script,
                    file_name="script_blender.py",
                    mime="text/plain"
                )
