# 🩺 Health Insurance Premium Prediction API

This project uses machine learning and FastAPI to predict health insurance premiums based on user input data like age, BMI, region, etc.

## 🔧 Tech Stack

- **Python 3.11**
- **FastAPI**
- **scikit-learn**
- **Uvicorn**
- **Pydantic**

## 📂 Project Structure

Insurance Premium Prediction/
│
├── app.py # FastAPI main file
├── model/
│ ├── model.pkl # Trained model
│ └── predict.py # Model inference
├── schema/
│ ├── user_input.py # Input data schema
│ └── prediction_response.py # Response schema
├── city_tier.py # City tier mapping (if any)
├── requirements.txt # Project dependencies
└── myenv/ # Virtual environment (local)

bash
Copy
Edit

## 🚀 How to Run Locally

### 1. Clone the repo

```bash
git clone https://github.com/yourusername/insurance-premium-api.git
cd insurance-premium-api
2. Create and activate virtual environment
bash
Copy
Edit
python -m venv venv
venv\Scripts\activate  # On Windows
3. Install dependencies
bash
Copy
Edit
pip install -r requirements.txt
4. Run the API
bash
Copy
Edit
uvicorn app:app --reload
5. Test Endpoints
Home: http://127.0.0.1:8000

Health Check: http://127.0.0.1:8000/health

🧠 Model
Trained using scikit-learn

Saved as a .pkl file and used for real-time predictions via FastAPI

📬 API Endpoints
Endpoint	Method	Description
/	GET	Home route
/health	GET	Health check for uptime
/predict	POST	Predict premium based on user input

🧑‍💻 Author
Yash Khandelwal
AI Intern @ Clover IT
📍 Jaipur, India