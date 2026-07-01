import streamlit as st
import os
from huggingface_hub import InferenceClient
# ---------------- CONFIG ----------------
HF_TOKEN = os.getenv("HF_TOKEN")
client = InferenceClient(token=HF_TOKEN)
# ---------------- UI ----------------
st.title("🍳 AI Recipe Creator")
ingredients = st.text_input("Enter ingredients")
# ---------------- ACTION ----------------
if st.button("Create Recipe"):
    if not ingredients.strip():
        st.warning("Please enter some ingredients.")
    elif not HF_TOKEN:
        st.error("HF_TOKEN secret key is missing.")
    else:
        prompt = f"""
Create a recipe using these ingredients:
{ingredients}
Include:
- Recipe Name
- Ingredients
- Step-by-Step Instructions
- Cooking Time
- Servings
"""
        with st.spinner("Generating recipe..."):
            try:
                response = client.chat.completions.create(
                    model="meta-llama/Llama-3.1-8B-Instruct",
                    messages=[
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ],
                    max_tokens=50,
                    temperature=0.7,
                    top_p=0.9
                )
                recipe = response.choices[0].message.content
                st.subheader("🍽 Your Recipe")
                st.markdown(recipe)
            except Exception as e:
                st.error(f"System Response: {e}")
