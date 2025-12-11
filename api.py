from fastapi import FastAPI
import tensorflow as tf
import pickle

app = FastAPI()

@app.get("/")
def home():
    return {"message": "VSP Engine API running"}

@app.post("/predict_volatility")
def predict():
    return {"volatility": "placeholder"}

print("API placeholder")