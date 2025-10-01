import joblib
import pandas as pd

def predict(data):
    model = joblib.load("ai/model.joblib")
    df = pd.DataFrame(data)
    return model.predict(df)

if __name__ == "__main__":
    test_data = [{"feature": 2}, {"feature": 5}]
    print(predict(test_data))
