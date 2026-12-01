
import streamlit as st
from model import predict_news
from langdetect import detect, DetectorFactory

DetectorFactory.seed = 0

st.set_page_config(
    page_title="AI Fake News Detector",
    page_icon="📰",
    layout="centered"
)

# YOUR PROFILE
st.sidebar.image(
    "https://github.com/nsrividya89-gif.png",
    width=120
)

st.sidebar.title("Srividya")
st.sidebar.write("@nsrividya89-gif")
st.sidebar.markdown(
    "[My GitHub Profile](https://github.com/nsrividya89-gif)"
)

st.sidebar.markdown("---")
st.sidebar.write("AI Project | Fake News Detection")

# MAIN WEBSITE
st.title("📰 AI-Based Fake News Detection System")
st.write("Detect potentially fake news using Artificial Intelligence.")
st.write("Supports English, Hindi and Bengali.")

example_news = [
    "Government announces new digital education policy.",
    "सरकार ने नई शिक्षा नीति की घोषणा की।",
    "সরকার নতুন শিক্ষানীতি ঘোষণা করেছে।",
    "Breaking: Celebrity X caught in controversy!",
    "COVID-19 vaccine distribution updates released."
]

st.subheader("💡 Try these examples:")
st.write(", ".join(example_news))

news_text = st.text_area(
    "Enter News Text / Headline",
    height=150
)

col1, col2 = st.columns(2)

with col1:
    check = st.button("🔍 Check News")

with col2:
    reset = st.button("🔄 Reset")

if reset:
    st.rerun()

if check:
    text = news_text.strip()

    if not text:
        st.warning("Please enter some news text.")
        st.stop()

    if len(text) < 15:
        st.warning("Please enter a longer news headline or paragraph.")
        st.stop()

    try:
        lang = detect(text)
        label, credibility = predict_news(text)

        st.subheader("🔍 Analysis Result")
        st.write(f"Detected Language: {lang}")

        if label == "REAL":
            st.success("✅ News is likely REAL")
        else:
            st.error("❌ News is likely FAKE")

        st.metric("Credibility Score", f"{credibility}%")
        st.progress(credibility / 100)

    except Exception as e:
        st.error(f"Prediction error: {e}")

st.markdown("---")
st.caption("AI-Based Fake News Detection System | Customized by Srividya")
st.caption("Original project attribution: See original repository README.")
st.markdown("[GitHub: nsrividya89-gif](https://github.com/nsrividya89-gif)")
