from fastapi import FastAPI
from fastapi.responses import JSONResponse
from schema.user_input import UserInput
from model.predict import predict_output, MODEL_VERSION , model 
from schema.prediction_response import PredictionResponse




app = FastAPI()  # create an instance of FastAPI named app



@app.get('/')
def home():
    return JSONResponse(status_code=200, content={'message': 'Welcome to the Health Insurance Premium Prediction API!'})    

@app.get('/health')
def health_check():
    return JSONResponse(status_code=200, content={'status': 'healthy', 'message': 'API is running smoothly!' , 'model_version': MODEL_VERSION})
        

@app.post('/predict', response_model=PredictionResponse)
def predict_premium(data: UserInput):

    user_input = {
        'bmi': data.bmi,
        'age_group': data.age_group,
        'lifestyle_risk': data.lifestyle_risk,
        'city_tier': data.city_tier,
        'income_lpa': data.income_lpa,
        'occupation': data.occupation
    }

    try:
        prediction = predict_output(user_input)  # call the predict_output function from model/predict.py

        # return the prediction as a JSON response

        return JSONResponse(status_code=200, content={'Response': prediction})

    

    except Exception as e:
        return JSONResponse(status_code=500, content={'error': str(e)}
               
    
         )


