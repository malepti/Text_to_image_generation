import torch
import streamlit as st
from diffusers import StableDiffusionPipeline

# Page title
st.title("🖼️ Text-to-Image Generator (Stable Diffusion v1.5)")

# Prompt input
prompt = st.text_input("Enter your prompt:", "a photo of an astronaut riding a horse on Mars")

# Generate button
if st.button("Generate Image"):
    with st.spinner("Loading model and generating image..."):
        # Load model only once
        if "pipe" not in st.session_state:
            st.session_state.pipe = StableDiffusionPipeline.from_pretrained(
                "runwayml/stable-diffusion-v1-5",
                torch_dtype=torch.float16
            ).to("cuda")

        # Generate image
        image = st.session_state.pipe(prompt).images[0]
        st.image(image, caption="Generated Image", use_column_width=True)
        image.save("generated.png")
        st.success("Image saved as generated.png")
