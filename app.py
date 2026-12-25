import streamlit as st
from google import genai
from pypdf import PdfReader

st.set_page_config(page_title="StudyMate AI", page_icon="🎓", layout="wide")

st.title("🎓 StudyMate AI — Smart Exam & Lecture Assistant")
st.markdown("Upload your lecture PDF or paste notes to generate **Smart Notes, Flashcards, and Practice Quizzes** instantly!")

with st.sidebar:
    st.header("⚙️ Setup")
    api_key = st.text_input("Enter your Gemini API Key:", type="password")
    st.markdown("[Get a Free API Key here](https://google.com)")
    
    st.divider()
    mode = st.radio(
        "Select Study Mode:",
        ["📝 Smart Notes & Summary", "🗂️ Study Flashcards", "❓ Practice Quiz (MCQs)"]
    )
    st.info("Built for SLAY HACKS 2026 🚀")

col1, col2 = st.columns(2)
with col1:
    uploaded_file = st.file_uploader("Upload Lecture PDF (Optional)", type=["pdf"])
with col2:
    user_text = st.text_area("Or paste your study notes here:", height=150, placeholder="Type your topic or paste lecture text here...")

extracted_text = ""
if uploaded_file is not None:
    reader = PdfReader(uploaded_file)
    for page in reader.pages:
        extracted_text += page.extract_text() or ""

final_content = extracted_text if extracted_text.strip() else user_text

if st.button("✨ Generate Study Material", type="primary", use_container_width=True):
    if not api_key:
        st.error("⚠️ Please enter your Gemini API Key in the sidebar first!")
    elif not final_content.strip():
        st.warning("⚠️ Please upload a PDF or paste some notes first!")
    else:
        with st.spinner("AI is generating your study material..."):
            try:
                clean_key = api_key.strip()
                if clean_key.startswith("AQ."):
                    client = genai.Client(vertexai=True, api_key=clean_key)
                else:
                    client = genai.Client(api_key=clean_key)
                
                if mode == "📝 Smart Notes & Summary":
                    prompt = f"You are an expert tutor. Create well-structured, easy-to-revise exam notes with bullet points, key definitions, and a quick summary from the following study material:\n\n{final_content[:15000]}"
                elif mode == "🗂️ Study Flashcards":
                    prompt = f"Create 8 high-yield study flashcards (Question & Answer format) from this material to help a student memorize key concepts:\n\n{final_content[:15000]}"
                else:
                    prompt = f"Create 5 multiple-choice questions (MCQs) with 4 options (A, B, C, D) from this material. Put all correct answers with short explanations at the very bottom:\n\n{final_content[:15000]}"

                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=prompt,
                )
                
                st.success("✅ Ready!")
                st.markdown("---")
                st.markdown(response.text)
                
            except Exception as e:
                st.error(f"Error: {e}")
