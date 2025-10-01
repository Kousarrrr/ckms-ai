import joblib
from sklearn.ensemble import IsolationForest
import pandas as pd
import os

def train_model():
    df = pd.DataFrame({"feature": [0, 1, 2, 3, 4, 5]})
    model = IsolationForest()
    model.fit(df)
    
    if not os.path.exists("ai"):
        os.makedirs("ai")
    joblib.dump(model, "ai/model.joblib")
    return "Model trained!"

if __name__ == "__main__":
    print(train_model())
