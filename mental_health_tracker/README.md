# 🧠 Mental Health Chatbot — Setup Guide

## What This Project Does
A Flask web app that:
1. Takes text or voice input describing how you feel
2. Predicts your **emotion** (14 classes: Happy, Sad, Angry, Stressed, Anxious, Depressed, Lonely, Tired, Excited, Motivated, Bored, Fear, Confused, Neutral)
3. Shows personalised **relaxation tips, breathing exercises & motivational quotes**
4. Stores your mood history and shows **charts** of your emotional trends

**Model accuracy: ~90% (LinearSVC + TF-IDF word + character n-grams)**

---

## Step-by-Step Setup in VS Code

### Step 1 — Open the project
1. Open **VS Code**
2. Go to **File → Open Folder**
3. Select the `mental_health_tracker` folder

---

### Step 2 — Create a virtual environment (recommended)

Open the VS Code terminal (`Ctrl+`` ` or Terminal → New Terminal`) and run:

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac / Linux
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` at the start of your terminal prompt.

---

### Step 3 — Install dependencies

```bash
pip install -r requirements.txt
```

This installs: Flask, scikit-learn, pandas, joblib, werkzeug, scipy.

---

### Step 4 — Train the model (generates mood_model.pkl)

```bash
python train_model.py
```

You should see output like:
```
Dataset: 1374 rows, 14 classes
Train accuracy : 1.0000
Test  accuracy : 0.9034
✅  Model saved → .../mood_model.pkl
```

> ⚠️ You MUST run this before starting the app. The model file is regenerated fresh.

---

### Step 5 — Run the app

```bash
python app.py
```

You should see:
```
 * Running on http://127.0.0.1:5000
```

---

### Step 6 — Open in your browser

Go to: **http://127.0.0.1:5000**

1. Click **Register** → create an account
2. **Log in** with your credentials
3. Type how you feel in the text box (or use the 🎙️ microphone button)
4. Click **Analyse My Mood**
5. See your mood prediction + personalised tips
6. Click **View Mood History** to see your emotion charts

---

## Project File Structure

```
mental_health_tracker/
│
├── app.py              ← Main Flask application
├── train_model.py      ← Trains & saves the ML model
├── model_loader.py     ← Loads model, vectorizers, clean_text helper
├── database.py         ← SQLite database helpers
├── suggestions.py      ← Personalised tips for each emotion
├── requirements.txt    ← Python dependencies
│
├── mood_dataset/
│   └── mood_dataset.csv   ← 1,374 labelled training examples (14 emotions)
│
├── mood_model.pkl      ← Saved model (created by train_model.py)
├── mood_tracker.db     ← SQLite database (auto-created on first run)
│
├── templates/
│   ├── login.html
│   ├── register.html
│   ├── index.html      ← Dashboard / input page
│   ├── result.html     ← Mood result + tips
│   └── chart.html      ← Mood history charts
│
└── static/
    └── style.css
```

---

## Bugs Fixed in This Version

| # | File | Bug | Fix |
|---|------|-----|-----|
| 1 | `mood_dataset.csv` | Only 25 rows → near-random accuracy | Rebuilt to 1,374 balanced rows |
| 2 | `train_model.py` | Wrong column names (`text`/`emotion` vs `Text`/`Emotion`) | Fixed column names |
| 3 | `train_model.py` | Naive Bayes model, low accuracy | Replaced with LinearSVC + TF-IDF (word+char ngrams) → **90%+** |
| 4 | `model_loader.py` | Relative path breaks when run from other directory | Uses `os.path.abspath(__file__)` |
| 5 | `database.py` | Relative path for DB file — same issue | Uses absolute path |
| 6 | `database.py` | `get_last_10()` returned `(mood, date)` but chart used it as `(date, mood)` | Fixed column order + reversed list |
| 7 | `app.py` | `load_model()` returned 2 values, now returns 3 | Updated to unpack `model, word_vec, char_vec` |
| 8 | `result.html` | Hardcoded tips, ignored dynamic suggestions from backend | Now renders `relaxation_tips`, `breathing_exercises`, `motivational_quotes` from Jinja |
| 9 | `chart.html` | Mood strings passed as Chart.js data → no line chart rendered | Converts moods to numeric scores; tooltips show mood names |
| 10 | `suggestions.py` | Missing data for 9 of 14 emotion classes | Complete data for all 14 emotions |
| 11 | — | No `requirements.txt` | Added |

---

## Supported Emotions

Happy · Sad · Angry · Stressed · Anxious · Depressed · Lonely · Tired · Excited · Motivated · Bored · Fear · Confused · Neutral

---

## Troubleshooting

**"Model not found" error**
→ Run `python train_model.py` first

**"Module not found" error**
→ Make sure your virtual environment is activated (`venv\Scripts\activate` on Windows)

**Port already in use**
→ Change the port: `app.run(debug=True, port=5001)`

**Voice input not working**
→ Chrome/Edge support it best. Firefox may not. Typing always works.

python -m pip install flask scikit-learn pandas joblib scipy werkzeug anthropic
python train_model.py
python app.py