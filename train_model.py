import pickle
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import PassiveAggressiveClassifier
import pandas as pd

# --- Sample dataset (you can expand later) ---
texts = [
    "India launches new education policy",            # Real
    "Indian women cricket team win World Cup 2025",   # Real
    "Aliens land in Chennai and take over Metro",     # Fake
    "Government announces new healthcare scheme",     # Real
    "Actor Tom Hanks arrested for bank robbery",      # Fake
    "Google CEO is Sundar Pichai",                    # Real
    "Indian government gives free iPhones to students" # Fake
]


# 1️⃣ Load dataset
df = pd.read_csv("news_dataset.csv")

# 2️⃣ Split data
X = df['text']
y = df['label']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 3️⃣ TF-IDF Vectorizer
vectorizer = TfidfVectorizer(stop_words='english', max_df=0.7)
tfidf_train = vectorizer.fit_transform(X_train)
tfidf_test = vectorizer.transform(X_test)

# 4️⃣ Model Training
model = PassiveAggressiveClassifier(max_iter=100)
model.fit(tfidf_train, y_train)

# 5️⃣ Accuracy
accuracy = model.score(tfidf_test, y_test) * 100
print(f"✅ Model trained successfully with accuracy: {accuracy:.2f}%")

# 6️⃣ Save model & vectorizer
with open('model.pkl', 'wb') as f:
    pickle.dump(model, f)

with open('vectorizer.pkl', 'wb') as f:
    pickle.dump(vectorizer, f)

print("✅ model.pkl and vectorizer.pkl saved successfully!")


labels = [1, 1, 0, 1, 0, 1, 0]  # 1 = Real, 0 = Fake

# --- Vectorize text ---
vectorizer = TfidfVectorizer(stop_words='english', max_df=0.7)
X = vectorizer.fit_transform(texts)
y = labels

# --- Train simple model ---
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = PassiveAggressiveClassifier(max_iter=50)
model.fit(X_train, y_train)

# --- Save model + vectorizer ---
model_data = {"model": model, "vectorizer": vectorizer}
with open("model.pkl", "wb") as f:
    pickle.dump(model_data, f)

print("✅ Model trained and saved as 'model.pkl' successfully!")
