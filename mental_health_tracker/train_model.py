import os
import re
import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC
from sklearn.metrics import accuracy_score, classification_report
from scipy.sparse import hstack

# ── Paths ──────────────────────────────────────────────────────────────────────
BASE_DIR    = os.path.dirname(os.path.abspath(__file__))
DATASET     = os.path.join(BASE_DIR, 'mood_dataset', 'mood_dataset.csv')
MODEL_PATH  = os.path.join(BASE_DIR, 'mood_model.pkl')


def clean_text(text: str) -> str:
    text = str(text).lower()
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    return re.sub(r'\s+', ' ', text).strip()


def main():
    # Load & clean
    df = pd.read_csv(DATASET)
    df['text'] = df['text'].apply(clean_text)

    print(f"Dataset: {df.shape[0]} rows, {df['emotion'].nunique()} classes")
    print(df['emotion'].value_counts().to_string())

    X_train, X_test, y_train, y_test = train_test_split(
        df['text'], df['emotion'],
        test_size=0.15, random_state=42, stratify=df['emotion']
    )

    # Combined TF-IDF: word n-grams + character n-grams
    word_vec = TfidfVectorizer(analyzer='word',    ngram_range=(1, 3), min_df=1, sublinear_tf=True)
    char_vec  = TfidfVectorizer(analyzer='char_wb', ngram_range=(3, 5), min_df=1, sublinear_tf=True)

    X_tr_w = word_vec.fit_transform(X_train);  X_te_w = word_vec.transform(X_test)
    X_tr_c = char_vec.fit_transform(X_train);  X_te_c = char_vec.transform(X_test)

    X_tr = hstack([X_tr_w, X_tr_c])
    X_te = hstack([X_te_w, X_te_c])

    # Linear SVM — best accuracy/speed trade-off for text classification
    model = LinearSVC(max_iter=5000, C=0.3)
    model.fit(X_tr, y_train)

    train_acc = accuracy_score(y_train, model.predict(X_tr))
    test_acc  = accuracy_score(y_test,  model.predict(X_te))

    print(f"\nTrain accuracy : {train_acc:.4f}")
    print(f"Test  accuracy : {test_acc:.4f}")
    print("\nClassification Report:")
    print(classification_report(y_test, model.predict(X_te)))

    # Save everything in one file
    joblib.dump({'word_vec': word_vec, 'char_vec': char_vec, 'model': model}, MODEL_PATH)
    print(f"\n✅  Model saved → {MODEL_PATH}")


if __name__ == '__main__':
    main()
