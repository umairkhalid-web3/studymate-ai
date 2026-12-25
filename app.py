import streamlit as st
from google import genai
from pypdf import PdfReader

st.set_page_config(page_title="StudyMate AI", page_icon="🎓", layout="wide")

st.title("🎓 StudyMate AI — Smart Exam & Lecture Assistant")
st.markdown("Apne lecture notes ya PDF upload karein aur foran **Summary, Flashcards, aur Practice Quiz** hasil karein!")

with st.sidebar:
    st.header("⚙️ Setup")
    api_key = st.text_input("Apni Gemini API Key dalein:", type="password")
    st.markdown("[Free API Key yahan se lein](https://google.com)")
    
    st.divider()
    mode = st.radio(
        "Kya generate karna hai?",
        ["📝 Smart Notes & Summary", "🗂️ Study Flashcards", "❓ Practice Quiz (MCQs)"]
    )
    st.info("Built for SLAY HACKS 2026 🚀")

col1, col2 = st.columns(2)
with col1:
    uploaded_file = st.file_uploader("Lecture PDF upload karein (Optional)", type=["pdf"])
with col2:
    user_text = st.text_area("Ya apne notes yahan paste karein:", height=150, placeholder="Yahan apna topic ya lecture text likhein...")

extracted_text = ""
if uploaded_file is not None:
    reader = PdfReader(uploaded_file)
    for page in reader.pages:
        extracted_text += page.extract_text() or ""

final_content = extracted_text if extracted_text.strip() else user_text

if st.button("✨ Generate Study Material", type="primary", use_container_width=True):
    if not api_key:
        st.error("⚠️ Pehle sidebar mein apni Gemini API Key dalein!")
    elif not final_content.strip():
        st.warning("⚠️ Please pehle koi PDF upload karein ya text paste karein!")
    else:
        with st.spinner("AI aap ke study notes tayar kar raha hai..."):
            try:
                client = genai.Client(api_key=api_key)
                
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
                
                st.success("✅ Tayar hai!")
                st.markdown("---")
                st.markdown(response.text)
                
            except Exception as e:
                st.error(f"Error aa gaya: {e}")
