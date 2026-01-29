import streamlit as st
from analysis.preprocess import split_sentences
from analysis.emotion import analyze_emotion
from analysis.coherence import coherence_score
from analysis.feedback import generate_feedback

st.set_page_config(page_title="ToneCraft", layout="centered")

st.title("🎨 ToneCraft")
st.subheader("AI Writing Tone & Logic Feedback")

text = st.text_area("Enter your English essay", height=220)

if st.button("Analyze"):
    if text.strip() == "":
        st.warning("Please enter some text.")
    else:
        sentences = split_sentences(text)
        emotions = analyze_emotion(sentences)
        coherence = coherence_score(sentences)
        feedback = generate_feedback(emotions, coherence)

        st.subheader("🧭 Coherence Score")
        st.write(round(coherence, 2))

        st.subheader("💬 Feedback")
        for f in feedback:
            st.write("- " + f)
