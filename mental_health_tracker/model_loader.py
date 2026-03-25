import os, re, joblib
from scipy.sparse import hstack

BASE_DIR   = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, 'mood_model.pkl')

# Keyword overrides for patterns the model struggles with
# Format: (keywords_any, required_none, forced_mood)
_OVERRIDES = [
    # Anxious patterns
    (['heart is racing','heart racing','heart pounding','chest tight','chest tightening',
      'panic attack','dread tomorrow','dreading ','hyperventilat','cant breathe',
      'butterflies in my stomach','spiral','spiraling','spiralling'], [], 'Anxious'),
    # Angry
    (['want to smash','want to punch','want to hit','fuming','livid','seething','outraged',
      'how dare','betrayed me','lied to me','disrespected'], [], 'Angry'),
    # Depressed
    (['what is the point','whats the point','no reason to','cant face the day',
      'dont want to exist','no will to live','giving up on life'], [], 'Depressed'),
    # Sad
    (['tears of','crying because','sobbing','wept','wept all day','broken heart',
      'devastated by','grieving '], [], 'Sad'),
    # Happy (positive emotion words)
    (['tears of joy','jumping for joy','best news ever','over the moon',
      'butterflies in a good','grinning ear'], [], 'Happy'),
    # Tired
    (['sick and tired','bone tired','dead tired','havent slept','no sleep',
      'sleep deprived','exhausted and','drained and'], [], 'Tired'),
    # Bored
    (['sick of this routine','same old','nothing to do','so bored',
      'mind numbingly'], [], 'Bored'),
    # Stressed
    (['boss is driving','work is killing','deadlines everywhere','too many meetings',
      'swamped with work'], [], 'Stressed'),
]

def clean_text(text: str) -> str:
    text = str(text).lower()
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    return re.sub(r'\s+', ' ', text).strip()

def _keyword_override(text_lower: str):
    for keywords, negatives, mood in _OVERRIDES:
        if any(k in text_lower for k in keywords):
            if not any(n in text_lower for n in negatives):
                return mood
    return None

def load_model():
    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError(f"Model not found at {MODEL_PATH}. Run train_model.py first.")
    bundle = joblib.load(MODEL_PATH)
    return bundle['model'], bundle['word_vec'], bundle['char_vec']

def predict_mood(text: str) -> str:
    """Predict mood with keyword override fallback."""
    model, word_vec, char_vec = load_model()
    cleaned = clean_text(text)
    # Check keyword overrides first
    override = _keyword_override(cleaned)
    if override:
        return override
    X = hstack([word_vec.transform([cleaned]), char_vec.transform([cleaned])])
    return model.predict(X)[0]
