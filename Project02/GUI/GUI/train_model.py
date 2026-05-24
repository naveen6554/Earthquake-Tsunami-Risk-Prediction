import pandas as pd
import joblib
import os

from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Models
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier

# 📁 Create models folder
if not os.path.exists("models"):
    os.makedirs("models")

# 📊 Load dataset (CHANGE PATH if needed)
df = pd.read_csv("C:\\Users\\nk568\\OneDrive\\Desktop\\Project02\\Global Earthquake-Tsunami Risk Assessment Dataset\\earthquake_data_tsunami.csv")

# ---------------------------
# 🎯 Features & Target
# ---------------------------
X = df.drop("tsunami", axis=1)
y = df["tsunami"]

# ---------------------------
# 🧹 Handle missing values
# ---------------------------
X = X.fillna(X.mean(numeric_only=True))

# ---------------------------
# ✂️ Train-test split
# ---------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ---------------------------
# 🤖 Models
# ---------------------------
models = {
    "logistic": LogisticRegression(max_iter=1000),
    "decision_tree": DecisionTreeClassifier(),
    "random_forest": RandomForestClassifier(),
    "knn": KNeighborsClassifier()
}

results = {}

# ---------------------------
# 🚀 Train models
# ---------------------------
for name, model in models.items():

    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)

    results[name] = round(acc * 100, 2)  # convert to %

    # 💾 Save model
    joblib.dump(model, f"models/{name}.pkl")

# 💾 Save accuracy dictionary
joblib.dump(results, "models/accuracy.pkl")

print("\n✅ Training Complete!\n")

# 📊 Print results
for model_name, acc in results.items():
    print(f"{model_name} accuracy: {acc}%")