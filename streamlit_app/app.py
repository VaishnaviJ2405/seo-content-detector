
import streamlit as st
import json
from utils.parser import extract_text_from_url
from utils.features import compute_features
from utils.scorer import predict_quality

st.set_page_config(page_title="SEO Content Quality & Duplicate Detector", layout="wide")

st.title("🔍 SEO Content Quality & Duplicate Detector")
st.write("Analyze any webpage for readability, word count, and SEO quality score.")

url = st.text_input("Enter URL to analyze:")

if st.button("Analyze"):
    if url:
        with st.spinner("Fetching and analyzing content..."):
            try:
                title, text = extract_text_from_url(url)
                features = compute_features(text)
                quality_label = predict_quality(features)
                is_thin = features['word_count'] < 500

                result = {
                    "url": url,
                    "title": title,
                    "word_count": features['word_count'],
                    "sentence_count": features['sentence_count'],
                    "readability": features['flesch_reading_ease'],
                    "quality_label": quality_label,
                    "is_thin": is_thin
                }

                st.success("Analysis Complete!")
                st.json(result)

                # Simple visual summary
                st.subheader("Summary")
                st.metric("Word Count", features['word_count'])
                st.metric("Readability (Flesch)", round(features['flesch_reading_ease'], 2))
                st.metric("Quality Label", quality_label)

            except Exception as e:
                st.error(f"Error: {e}")
    else:
        st.warning("Please enter a valid URL.")
