
import streamlit as st

from prompts import generate_prompt
from gemini_client import generate_content
from content_processor import process_content


# --------------------------------
# 1. Page Configuration
# --------------------------------

st.set_page_config(
    page_title="AI Content Generator",
    page_icon="✍️",
    layout="centered"
)


# --------------------------------
# 2. Application Heading
# --------------------------------

st.title("✍️ AI Content Generator")

st.write(
    "Generate engaging blog posts and social media captions using AI."
)


# --------------------------------
# 3. User Inputs
# --------------------------------

topic = st.text_area(
    "Enter your topic",
    placeholder="Example: Artificial Intelligence in Healthcare"
)

content_type = st.selectbox(
    "Select Content Type",
    ["Blog Post", "Social Media Caption"]
)

tone = st.selectbox(
    "Select Tone",
    ["Professional", "Friendly", "Creative", "Informative", "Casual"]
)

length = st.selectbox(
    "Select Content Length",
    ["Short", "Medium", "Long"]
)


# --------------------------------
# 4. Generate Content
# --------------------------------

if st.button("Generate Content", use_container_width=True):

    if not topic.strip():
        st.warning("Please enter a topic.")

    else:
        with st.spinner("Generating your content..."):

            prompt = generate_prompt(
                topic,
                content_type,
                tone,
                length
            )

            generated_text = generate_content(prompt)

            if generated_text:

                result = process_content(generated_text)

                if result:
                    st.session_state["result"] = result
                else:
                    st.error("Generated content is empty.")

            else:
                st.error("Unable to generate content. Please try again.")


# --------------------------------
# 5. Display Generated Content
# --------------------------------

if "result" in st.session_state:

    result = st.session_state["result"]

    st.markdown("---")
    st.subheader("Generated Content")

    st.write(result["content"])

    col1, col2 = st.columns(2)

    col1.metric("Word Count", result["word_count"])
    col2.metric("Character Count", result["character_count"])
