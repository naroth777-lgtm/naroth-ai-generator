import streamlit as st
from openai import OpenAI
import base64

st.set_page_config(page_title="Naroth's Ultimate AI Generator", layout="wide")
st.title("🎨 Naroth's Ultimate AI Generator")
st.markdown("Powered by GPT-Image-2 with custom styles and instant downloads!")

# Secure input for your API key
api_key = st.sidebar.text_input("🔑 Enter your OpenAI API Key:", type="password")

# Custom Art Style Dropdown
style = st.selectbox("🎭 Choose an Art Style:", [
    "None (Use prompt as is)", 
    "Real Camera Photo",  # <-- NEW REALISTIC OPTION!
    "Cyberpunk", 
    "Anime", 
    "Oil Painting", 
    "3D Render", 
    "Cinematic"
])

prompt = st.text_area("Enter your image prompt:", "A portrait of a man in a busy street")

if st.button("🚀 Generate Image"):
    if not api_key:
        st.error("⚠️ Please enter your API key in the sidebar!")
    elif prompt:
        # The "Secret Sauce": Custom keywords for each style
        style_modifiers = {
            "Real Camera Photo": "shot on Canon EOS R5, 85mm lens, f/1.8, natural lighting, shallow depth of field, film grain, realistic skin texture, unposed, raw photo, no retouching",
            "Cyberpunk": "cyberpunk style, neon lights, futuristic, highly detailed, dark atmosphere",
            "Anime": "anime style, studio ghibli, vibrant colors, detailed illustration",
            "Oil Painting": "oil painting style, textured brushstrokes, classical art, masterpiece",
            "3D Render": "3D render, octane render, unreal engine 5, 8k resolution, perfect lighting",
            "Cinematic": "cinematic lighting, dramatic composition, movie still, 35mm film, color graded"
        }
        
        # Combine prompt and style automatically
        final_prompt = prompt
        if style in style_modifiers:
            final_prompt = f"{prompt}, {style_modifiers[style]}"
            
        with st.spinner("⚡ Generating your masterpiece..."):
            try:
                client = OpenAI(api_key=api_key)
                response = client.images.generate(
                    model="gpt-image-2",
                    prompt=final_prompt,
                    size="1024x1024", 
                    quality="low", 
                    n=1
                )
                
                # Handle both URL and raw code formats
                image_data = response.data[0]
                if image_data.url:
                    image_to_show = image_data.url
                elif image_data.b64_json:
                    image_to_show = base64.b64decode(image_data.b64_json)
                else:
                    st.error("❌ The AI didn't return an image.")
                    st.stop()
                    
                st.success("✅ Image generated successfully!")
                st.image(image_to_show, caption=f"Prompt: {final_prompt}", width="stretch")
                
                # Download Button
                st.download_button(
                    label="📥 Download Image to PC",
                    data=image_to_show,
                    file_name="naroth_ai_art.png",
                    mime="image/png"
                )
                
            except Exception as e:
                st.error(f"❌ Error: {e}")