
import os
import joblib
import numpy as np

# Dynamically find the model path (works locally and on Streamlit Cloud)
MODEL_PATH = os.path.join(os.path.dirname(__file__), '..', '..', 'models', 'quality_model.pkl')
model = joblib.load(MODEL_PATH)

def predict_quality(features):
    data = np.array([[features['word_count'], features['sentence_count'], features['flesch_reading_ease']]])
    return model.predict(data)[0]
