from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import streamlit as st
from langchain_core.prompts import PromptTemplate, load_prompt

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-flash-latest")

st.title("Research Assistant with Gemini")

paper_input = st.selectbox(
    "Select a paper",
    [
        "LSTM",
        "LANGCHAIN",
        "LANGRAPH",
        "Transformers",
    ],
)

style_input = st.selectbox(
    "Select Style ",
    [
        "Attention Is All You Need",
        "BERT Pre-training of Deep Bidirectional Transformers",
        "GPT-3: Language Models are Few-Shot Learners",
        "Diffusion Models Beat GANs on Image Synthesis",
    ],
)

character_input_length = st.selectbox(
    "Select a summary style",
    [
        "Very Concise Definition Only",
        "Detailed Explanation",
        "Technical Overview",
        "Layman's Terms",
    ],
)

prompt_template = load_prompt("03Prompts/research_assistant_geminiPrompt.json")

if st.button("Generate Summary"):
    prompt_to_model = prompt_template.format(
        paper_input=paper_input,
        style_input=style_input,
        character_input_length=character_input_length,
    )

    st.subheader("Generated Summary (streaming):")

    def stream_chunks():
        for chunk in model.stream(prompt_to_model):
            content = getattr(chunk, "content", "")
            if isinstance(content, str):
                yield content
            elif isinstance(content, list):
                for part in content:
                    if isinstance(part, str):
                        yield part
                    elif isinstance(part, dict) and "text" in part:
                        yield part["text"]

    st.write_stream(stream_chunks())
