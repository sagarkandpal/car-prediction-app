from fastapi import FastAPI
from fastapi.responses import JSONResponse
from schema import CarFeatures, PredictionResponse
from model import load_artifacts, predict_price
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(title="Car Price Prediction API", description="API for predicting car prices based on features", version="1.0.")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.on_event("startup")
def startup_event():
    load_artifacts()

    @app.get("/")
    def test():
        return JSONResponse(
            status_code=200,
            content={"success": True, "message": "Car Price Prediction API is running."}
        )
    
    @app.post("/predict", response_model=PredictionResponse)
    def predict(features: CarFeatures):
        price = predict_price(features.model_dump())
        return PredictionResponse(predicted_price=price)

    
    

