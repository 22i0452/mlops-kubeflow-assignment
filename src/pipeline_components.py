import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error
import joblib

def extract_data(path="data/raw_data.csv"):
    return path

def preprocess_data(path):
    df = pd.read_csv(path)
    X = df.drop("MedHouseVal", axis=1)
    y = df["MedHouseVal"]
    X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, random_state=42)
    train_p = "data/train.csv"
    test_p = "data/test.csv"
    pd.concat([X_tr, y_tr], axis=1).to_csv(train_p, index=False)
    pd.concat([X_te, y_te], axis=1).to_csv(test_p, index=False)
    return train_p, test_p

def train_model(train_p):
    df = pd.read_csv(train_p)
    X = df.drop("MedHouseVal", axis=1)
    y = df["MedHouseVal"]
    m = RandomForestRegressor()
    m.fit(X, y)
    mp = "model.pkl"
    joblib.dump(m, mp)
    return mp

def evaluate_model(mp, test_p):
    df = pd.read_csv(test_p)
    X = df.drop("MedHouseVal", axis=1)
    y = df["MedHouseVal"]
    m = joblib.load(mp)
    p = m.predict(X)
    mse = mean_squared_error(y, p)
    out = "metrics.txt"
    with open(out, "w") as f:
        f.write(str(mse))
    return out
