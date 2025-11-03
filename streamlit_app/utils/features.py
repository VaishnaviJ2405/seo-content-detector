# streamlit_app/utils/features.py
import nltk
nltk.download('punkt_tab', quiet=True)
import re
import textstat
from nltk.tokenize import sent_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer

def compute_features(text):
    clean_text = re.sub(r'[^a-z\s]', '', text.lower())
    word_count = len(clean_text.split())
    sentence_count = len(sent_tokenize(text))
    readability = textstat.flesch_reading_ease(text)
    return {
        'clean_text': clean_text,
        'word_count': word_count,
        'sentence_count': sentence_count,
        'flesch_reading_ease': readability
    }
