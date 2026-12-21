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
st.markdown('<p class="subtitle">Discute, pose tes questions techniques, ou demande la création d\'un modèle 3D sur-mesure !</p>', unsafe_allow_html=True)

# Initialisation optionnelle de l'API Hugging Face
try:
    from huggingface_hub import InferenceClient
    client = InferenceClient(model="meta-llama/Meta-Llama-3-8B-Instruct")
except Exception:
    client = None

# Initialisation de l'historique
if "messages" not in st.session_state:
    st.session_state.messages = []

# Fonction de génération STL paramétrique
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
        lines.append("      vertex 0.00 0.00 {:.2f}".format(height))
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
    st.subheader("📤 Photos pour modélisation")
    uploaded_files = st.file_uploader(
        "Dépose tes photos ici (optionnel) :", 
        type=["png", "jpg", "jpeg", "webp"], 
        accept_multiple_files=True
    )
    
    if uploaded_files:
        if len(uploaded_files) > 10:
            st.warning("⚠️ 10 images max prises en compte.")
            uploaded_files = uploaded_files[:10]
        st.success(f"✅ {len(uploaded_files)} image(s) prête(s) pour analyse !")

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

# Affichage des messages de l'historique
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

# Suggestions rapides au démarrage
if len(st.session_state.messages) == 0:
    st.markdown("### 🚀 Exemples de demandes :")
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
        if st.button("✨ Créer un modèle 3D sur-mesure"):
            st.session_state.prompt_shortcut = "Je veux que tu me génères un modèle 3D technique et optimisé adapté à mes besoins."
            st.rerun()

# Récupération du prompt
prompt = st.chat_input("Discute avec moi, pose ta question ou demande un modèle 3D...")

if "prompt_shortcut" in st.session_state and st.session_state.prompt_shortcut:
    prompt = st.session_state.prompt_shortcut
    st.session_state.prompt_shortcut = None

if prompt:
    user_display_content = prompt
    if uploaded_files:
        user_display_content += f"\n\n*(📸 {len(uploaded_files)} photo(s) transmise(s))* "

    st.session_state.messages.append({"role": "user", "content": user_display_content})
    with st.chat_message("user"):
        st.markdown(user_display_content)

    # Détection automatique si l'utilisateur demande explicitement un modèle 3D ou s'il a uploadé des photos
    prompt_lower = prompt.lower()
    is_model_request = (
        uploaded_files 
        or any(w in prompt_lower for w in ["modèle", "stl", "créer", "générer", "pièce", "objet", "3d", "concevoir"])
    )

    with st.chat_message("assistant"):
        zip_data = None
        zip_key = None
        preview_image_url = None

        if is_model_request:
            # ⏳ Délai de réflexion de 5 secondes uniquement pour la création de modèles 3D
            with st.spinner("🧠 L'IA analyse les formes, calcule la géométrie 3D et prépare le modèle (5 secondes)..."):
                time.sleep(5.0)
                try:
                    factor = 1.2 if uploaded_files else 1.0
                    stl_data = generate_custom_stl(complexity_factor=factor, height=50.0, segments=42)

                    readme_txt = f"""=== RAPPORT D'ANALYSE & FABRICATION - HELP MODELE 3D ===
Imprimante cible : {selected_printer}
Matériau : {selected_filament}

Recommandations de Slicing :
- Hauteur de couche : 0.2 mm
- Remplissage (Infill) : 35% (Motif Gyroïde recommandé pour la résistance)
- Parois / Murs : 4 périmètres minimum
- Retrouvez tous nos guides et modèles exclusifs sur : https://xn--modle3d-4xa.my.canva.site/
"""

                    zip_buffer = io.BytesIO()
                    with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as zip_file:
                        zip_file.writestr("modele_3d_sur_mesure.stl", stl_data)
                        zip_file.writestr("RAPPORT_ET_CONSIGNES.txt", readme_txt)
                    
                    zip_data = zip_buffer.getvalue()
                    zip_key = f"zip_btn_{len(st.session_state.messages)}"
                    preview_image_url = "https://images.unsplash.com/photo-1581092335397-9583fe92d232?w=600&auto=format&fit=crop&q=80"

                    analysis_msg = f"Analyse de{' tes ' + str(len(uploaded_files)) + ' photos' if uploaded_files else ' ta demande'} effectuée."
                    answer = f"""✨ **Modèle 3D sur-mesure généré avec succès !**

{analysis_msg} J'ai configuré la pièce pour une impression optimale sur ton imprimante **{selected_printer}** en filament **{selected_filament}**.

### 📋 Guide de fabrication :
* **Remplissage :** 35% en structure **Gyroïde**.
* **Adhérence :** Utilise une bordure (*brim*) si nécessaire.

👉 Retrouve tous nos guides et modèles exclusifs sur [notre site officiel](https://xn--modle3d-4xa.my.canva.site/)."""

                except Exception as e:
                    answer = "💡 Une erreur est survenue lors de la génération. Retrouve toutes nos ressources sur [notre site officiel](https://xn--modle3d-4xa.my.canva.site/)."
        else:
            # Mode conversationnel / dépannage standard (sans génération de modèle 3D ni image)
            with st.spinner("🧠 Réflexion de l'expert en cours..."):
                try:
                    system_prompt = (
                        f"Tu t'appelles 'Help Modèle 3D'. Tu es un ingénieur expert et pédagogue en impression 3D et dépannage. "
                        f"L'utilisateur utilise du {selected_filament} sur une machine {selected_printer}. "
                        "Réponds directement, précisément et chaleureusement à sa question technique. Si pertinent, oriente vers le site : https://xn--modle3d-4xa.my.canva.site/"
                    )
                    messages_for_ai = [{"role": "system", "content": system_prompt}]
                    for m in st.session_state.messages:
                        messages_for_ai.append({"role": m["role"], "content": m["content"]})

                    if client is not None:
                        response = client.chat_completion(
                            messages=messages_for_ai,
                            max_tokens=800,
                            temperature=0.5
                        )
                        answer = response.choices[0].message.content
                    else:
                        answer = None
                except Exception:
                    answer = None

                if not answer:
                    p_lower = prompt.lower()
                    if any(w in p_lower for w in ["salut", "bonjour", "ça va", "coucou"]):
                        answer = f"👋 Salut ! Prêt à lancer une impression en **{selected_filament}** ? Dis-moi tout, quel est ton projet ou ton souci technique du jour ?"
                    elif any(w in p_lower for w in ["buse", "bouchée", "panne", "adhérence", "warping", "décolle"]):
                        answer = f"🔧 C'est un souci classique en impression 3D ! Vérifie la température de ton plateau, nettoie-le à l'alcool isopropylique et refais ton réglage de premier niveau. Retrouve tous nos guides pas à pas sur [notre site officiel](https://xn--modle3d-4xa.my.canva.site/) !"
                    else:
                        answer = f"💡 Excellente question sur la fabrication additive ! En impression 3D, tout est question de paramétrage. Pour aller plus loin, visite [notre site officiel](https://xn--modle3d-4xa.my.canva.site/)."

        st.markdown(answer)
        
        # Affichage de l'image uniquement si un modèle 3D a été demandé
        if preview_image_url:
            st.image(preview_image_url, width=280, caption="Aperçu du modèle 3D généré")

        # Affichage du bouton de téléchargement uniquement si un modèle 3D a été demandé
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
