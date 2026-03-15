# app.py — Beautiful AI Video Agent with Modern UI
import base64
import time

import requests
import streamlit as st

# ═══════════════════════════════════════════════════════════
# PAGE CONFIG & CUSTOM STYLING
# ═══════════════════════════════════════════════════════════
st.set_page_config(
    page_title="Groq Creative Studio",
    page_icon="🎬",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# Custom CSS for beautiful UI
st.markdown(
    """
<style>
    .main, .stApp {
        background: radial-gradient(circle at top right, #3a1c71 0%, #1d2b64 45%, #0f2027 100%);
    }

    .content-card {
        background: rgba(255, 255, 255, 0.96);
        border-radius: 20px;
        padding: 2rem;
        box-shadow: 0 18px 48px rgba(0, 0, 0, 0.35);
        backdrop-filter: blur(12px);
        margin: 1rem 0;
    }

    .main-header {
        text-align: center;
        padding: 2rem 0 1rem 0;
        color: white;
        text-shadow: 2px 2px 8px rgba(0,0,0,0.5);
    }

    .main-title {
        font-size: 3.2rem;
        font-weight: 800;
        margin-bottom: 0.5rem;
        background: linear-gradient(60deg, #ffffff, #90e0ef);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }

    .main-subtitle {
        font-size: 1.15rem;
        color: rgba(255, 255, 255, 0.92);
        font-weight: 300;
    }

    .feature-card {
        background: linear-gradient(145deg, #4361ee 0%, #7209b7 100%);
        color: white;
        padding: 1.1rem;
        border-radius: 14px;
        text-align: center;
        margin: 0.6rem 0;
        box-shadow: 0 8px 20px rgba(0, 0, 0, 0.28);
    }

    .feature-icon {
        font-size: 2.4rem;
        margin-bottom: 0.2rem;
    }

    .feature-title {
        font-size: 1rem;
        font-weight: 700;
        margin-bottom: 0.2rem;
    }

    .stButton > button {
        background: linear-gradient(145deg, #4cc9f0 0%, #4361ee 100%);
        color: white;
        border: none;
        padding: 0.95rem 1.5rem;
        font-size: 1.1rem;
        font-weight: 700;
        border-radius: 999px;
        box-shadow: 0 10px 20px rgba(67, 97, 238, 0.45);
    }

    .stButton > button:hover {
        transform: translateY(-2px);
    }

    .stTextArea textarea {
        border-radius: 14px;
        border: 2px solid #4361ee;
        padding: 0.9rem;
        font-size: 1rem;
    }

    .stProgress > div > div {
        background: linear-gradient(90deg, #7209b7 0%, #4cc9f0 100%);
    }

    .result-section {
        background: white;
        border-radius: 14px;
        padding: 1.2rem;
        margin: 1rem 0;
        box-shadow: 0 5px 14px rgba(0, 0, 0, 0.1);
    }

    .section-title {
        color: #3a0ca3;
        font-size: 1.25rem;
        font-weight: 700;
        margin-bottom: 0.75rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }

    .status-badge {
        display: inline-block;
        background: #4361ee;
        color: white;
        padding: 0.3rem 1rem;
        border-radius: 20px;
        font-size: 0.9rem;
        font-weight: 600;
        margin: 0.2rem;
    }
</style>
""",
    unsafe_allow_html=True,
)

# ═══════════════════════════════════════════════════════════
# HEADER
# ═══════════════════════════════════════════════════════════
st.markdown(
    """
<div class="main-header">
    <div class="main-title">⚡ Groq Creative Studio</div>
    <div class="main-subtitle">Groq-driven scripts + cinematic images + audio narration</div>
</div>
""",
    unsafe_allow_html=True,
)

# ═══════════════════════════════════════════════════════════
# API KEYS CHECK
# ═══════════════════════════════════════════════════════════
GROQ_KEY = st.secrets.get("GROQ_API_KEY")
LEONARDO_KEY = st.secrets.get("LEONARDO_KEY")
ELEVENLABS_KEY = st.secrets.get("ELEVENLABS_KEY")

if not all([GROQ_KEY, LEONARDO_KEY, ELEVENLABS_KEY]):
    st.markdown(
        """
    <div class="content-card">
        <div style="text-align: center; padding: 1rem;">
            <h2 style="color: #d90429;">🔑 API Keys Required</h2>
            <p style="font-size: 1.05rem; color: #555; margin: 1rem 0;">
                Add your API keys in <strong>Settings → Secrets</strong> to unlock generation.
            </p>
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

    st.info("📋 API links")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("🚀 [Groq API](https://console.groq.com/keys)")
        st.markdown("🖼️ [Leonardo AI](https://app.leonardo.ai/account/api-keys)")
    with col2:
        st.markdown("🎤 [ElevenLabs](https://elevenlabs.io)")

    st.code(
        """GROQ_API_KEY = "gsk_..."
LEONARDO_KEY = "your-leonardo-key"
ELEVENLABS_KEY = "your-elevenlabs-key"
""",
        language="toml",
    )
    st.stop()

# ═══════════════════════════════════════════════════════════
# FEATURE SHOWCASE
# ═══════════════════════════════════════════════════════════
st.markdown('<div class="content-card">', unsafe_allow_html=True)
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(
        """
    <div class="feature-card">
        <div class="feature-icon">🧠</div>
        <div class="feature-title">Groq for All Writing</div>
        <div style="font-size: 0.85rem; opacity: 0.9;">Draft + Polish with one provider</div>
    </div>
    """,
        unsafe_allow_html=True,
    )

with col2:
    st.markdown(
        """
    <div class="feature-card">
        <div class="feature-icon">🖼️</div>
        <div class="feature-title">Image Builder</div>
        <div style="font-size: 0.85rem; opacity: 0.9;">Leonardo cinematic art output</div>
    </div>
    """,
        unsafe_allow_html=True,
    )

with col3:
    st.markdown(
        """
    <div class="feature-card">
        <div class="feature-icon">🎧</div>
        <div class="feature-title">Audio Narration</div>
        <div style="font-size: 0.85rem; opacity: 0.9;">ElevenLabs voice generation</div>
    </div>
    """,
        unsafe_allow_html=True,
    )

st.markdown('</div>', unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════
# AI FUNCTIONS
# ═══════════════════════════════════════════════════════════

def chat_with_groq(messages, model):
    response = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={"Authorization": f"Bearer {GROQ_KEY}"},
        json={"model": model, "messages": messages, "max_tokens": 350, "temperature": 0.8},
        timeout=60,
    )
    response.raise_for_status()
    payload = response.json()
    return payload["choices"][0]["message"]["content"]


def create_story(prompt, model_name):
    """Generate and enhance story with Groq only."""
    try:
        raw = chat_with_groq(
            [
                {
                    "role": "user",
                    "content": f"Write a vivid cinematic scene in <=120 words from this idea: {prompt}",
                }
            ],
            model_name,
        )

        enhanced = chat_with_groq(
            [
                {
                    "role": "system",
                    "content": "You are a creative director. Polish writing with strong visuals while staying concise.",
                },
                {
                    "role": "user",
                    "content": f"Improve this scene for image and narration generation (<=140 words):\n\n{raw}",
                },
            ],
            model_name,
        )
        return raw, enhanced
    except Exception as error:
        st.error(f"❌ Story generation failed: {error}")
        return None, None


def generate_image(prompt, style_preset):
    """Generate image with Leonardo AI."""
    try:
        response = requests.post(
            "https://cloud.leonardo.ai/api/rest/v1/generations",
            headers={"Authorization": f"Bearer {LEONARDO_KEY}"},
            json={
                "prompt": f"{style_preset}. cinematic, detailed, high quality: {prompt}",
                "width": 896,
                "height": 512,
                "num_images": 1,
            },
            timeout=60,
        )
        response.raise_for_status()
        job_id = response.json()["sdGenerationJob"]["generationId"]

        for _ in range(25):
            time.sleep(3)
            poll_response = requests.get(
                f"https://cloud.leonardo.ai/api/rest/v1/generations/{job_id}",
                headers={"Authorization": f"Bearer {LEONARDO_KEY}"},
                timeout=60,
            )
            poll_response.raise_for_status()
            data = poll_response.json()

            if data["generations_by_pk"]["status"] == "COMPLETE":
                image_url = data["generations_by_pk"]["generated_images"][0]["url"]
                return requests.get(image_url, stream=True, timeout=60).content

        st.warning("⏱️ Image generation timed out")
        return None
    except Exception as error:
        st.error(f"❌ Image generation failed: {error}")
        return None


def generate_voice(text, voice_id):
    """Generate voice with ElevenLabs."""
    try:
        response = requests.post(
            f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}",
            headers={"xi-api-key": ELEVENLABS_KEY},
            json={
                "text": text,
                "voice_settings": {"stability": 0.7, "similarity_boost": 0.85},
                "model_id": "eleven_multilingual_v2",
            },
            timeout=60,
        )
        response.raise_for_status()
        return response.content
    except Exception as error:
        st.error(f"❌ Voice generation failed: {error}")
        return None


# ═══════════════════════════════════════════════════════════
# MAIN INPUT SECTION
# ═══════════════════════════════════════════════════════════
st.markdown('<div class="content-card">', unsafe_allow_html=True)
st.markdown(
    '<h2 style="color: #3a0ca3; text-align: center; margin-bottom: 1rem;">✨ Describe Your Idea</h2>',
    unsafe_allow_html=True,
)

config_col1, config_col2 = st.columns(2)
with config_col1:
    selected_model = st.selectbox(
        "Groq Text Model",
        ["llama-3.3-70b-versatile", "mixtral-8x7b-32768", "llama3-70b-8192"],
        index=0,
    )
with config_col2:
    image_style = st.selectbox(
        "Image Style",
        ["cinematic realism", "fantasy concept art", "anime movie style", "noir lighting"],
        index=0,
    )

voice_options = {
    "Rachel (warm)": "21m00Tcm4TlvDq8ikWAM",
    "Adam (deep)": "pNInz6obpgDQGcFmaJgB",
    "Bella (expressive)": "EXAVITQu4vr4xnSDxMaL",
}
voice_label = st.selectbox("Narration Voice", list(voice_options.keys()), index=0)

with st.expander("💡 Prompt examples"):
    examples = [
        "A cyberpunk pilot flying through neon storms above Tokyo",
        "A lost city under the ocean discovered by deep-sea explorers",
        "A desert temple that awakens when moonlight touches it",
        "A mountain village in clouds with floating lantern festivals",
    ]
    for example in examples:
        if st.button(example, key=example):
            st.session_state.prompt = example

prompt = st.text_area(
    "Your creative direction",
    height=120,
    value=st.session_state.get("prompt", ""),
    placeholder="Example: A mysterious lighthouse on a stormy cliff, lightning across the ocean, cinematic moonlight...",
)

st.markdown('</div>', unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════
# GENERATE BUTTON
# ═══════════════════════════════════════════════════════════
generate_col1, generate_col2, generate_col3 = st.columns([1, 2, 1])
with generate_col2:
    generate_button = st.button("🎬 Generate Story + Image + Audio", type="primary", use_container_width=True)

# ═══════════════════════════════════════════════════════════
# GENERATION PROCESS
# ═══════════════════════════════════════════════════════════
if generate_button and prompt:
    st.markdown('<div class="content-card">', unsafe_allow_html=True)

    progress = st.progress(0)
    status = st.empty()

    status.markdown('<div class="status-badge">📝 Groq is writing your scene...</div>', unsafe_allow_html=True)
    raw, final_text = create_story(prompt, selected_model)

    if raw and final_text:
        progress.progress(25)

        st.markdown('<div class="result-section">', unsafe_allow_html=True)
        st.markdown('<div class="section-title">📖 Story Output</div>', unsafe_allow_html=True)
        tab1, tab2 = st.tabs(["✨ Polished", "📄 Draft"])
        with tab1:
            st.write(final_text)
        with tab2:
            st.write(raw)
        st.markdown('</div>', unsafe_allow_html=True)

        status.markdown('<div class="status-badge">🖼️ Rendering image...</div>', unsafe_allow_html=True)
        image_data = generate_image(final_text, image_style)

        if image_data:
            progress.progress(60)
            st.markdown('<div class="result-section">', unsafe_allow_html=True)
            st.markdown('<div class="section-title">🖼️ Generated Image</div>', unsafe_allow_html=True)
            st.image(image_data, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)

            status.markdown('<div class="status-badge">🎧 Creating narration...</div>', unsafe_allow_html=True)
            audio_data = generate_voice(final_text, voice_options[voice_label])

            if audio_data:
                progress.progress(85)
                st.markdown('<div class="result-section">', unsafe_allow_html=True)
                st.markdown('<div class="section-title">🎵 Audio Narration</div>', unsafe_allow_html=True)
                st.audio(audio_data, format="audio/mp3")
                st.markdown('</div>', unsafe_allow_html=True)

                image_b64 = base64.b64encode(image_data).decode()
                audio_b64 = base64.b64encode(audio_data).decode()

                st.markdown('<div class="result-section">', unsafe_allow_html=True)
                st.markdown('<div class="section-title">🎥 Visual + Audio Preview</div>', unsafe_allow_html=True)
                st.markdown(
                    f"""
                <div style="position: relative; width: 100%; border-radius: 18px; overflow: hidden; box-shadow: 0 16px 35px rgba(0,0,0,0.3);">
                    <img src="data:image/png;base64,{image_b64}" style="width: 100%; display: block;"/>
                    <audio controls autoplay style="width: 100%; position: absolute; bottom: 0; background: rgba(0,0,0,0.7);">
                        <source src="data:audio/mp3;base64,{audio_b64}" type="audio/mp3"/>
                    </audio>
                </div>
                """,
                    unsafe_allow_html=True,
                )
                st.markdown('</div>', unsafe_allow_html=True)

                progress.progress(100)
                status.markdown(
                    '<div class="status-badge" style="background: #2a9d8f;">✅ Done! Your creative package is ready.</div>',
                    unsafe_allow_html=True,
                )

                dl1, dl2, dl3 = st.columns(3)
                with dl1:
                    st.download_button("📥 Download Image", image_data, "scene.png", "image/png", use_container_width=True)
                with dl2:
                    st.download_button("📥 Download Audio", audio_data, "narration.mp3", "audio/mp3", use_container_width=True)
                with dl3:
                    st.download_button("📥 Download Story", final_text, "story.txt", "text/plain", use_container_width=True)

    st.markdown('</div>', unsafe_allow_html=True)
elif generate_button:
    st.warning("⚠️ Please enter a prompt first.")

# ═══════════════════════════════════════════════════════════
# FOOTER
# ═══════════════════════════════════════════════════════════
st.markdown(
    """
<div style="text-align: center; padding: 2rem; color: white; margin-top: 2rem;">
    <p style="font-size: 0.92rem; opacity: 0.95;">
        Powered by Groq ⚡ Leonardo 🎨 ElevenLabs 🎙️
    </p>
    <p style="font-size: 0.8rem; opacity: 0.7;">Beautiful multimodal generation in one flow.</p>
</div>
""",
    unsafe_allow_html=True,
)
