from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pandas as pd
import pickle
import os

app = FastAPI(
    title="Smart-PM AI API",
    description="API untuk kalkulasi AI Risk Score menggunakan Random Forest (POC Hackathon KIC 2026)",
    version="1.0.0"
)

# Load Model
model_path = os.path.join(os.path.dirname(__file__), 'rf_model.pkl')
rf_model = None
feature_cols = None

if os.path.exists(model_path):
    with open(model_path, 'rb') as f:
        data = pickle.load(f)
        rf_model = data['model']
        feature_cols = data['features']

class ComponentData(BaseModel):
    komponen: str
    hm_maks: int
    hm_sisa_persen: float
    operating_intensity: int
    failure_history_count: int

@app.get("/")
def read_root():
    return {"message": "Selamat datang di Smart-PM AI API. Gunakan endpoint /predict untuk AI Risk Score."}

@app.post("/predict")
def predict_risk(data: ComponentData):
    if rf_model is None:
        raise HTTPException(status_code=500, detail="Model belum ditrain. Jalankan ai_model.py terlebih dahulu.")
        
    # Buat dataframe 1 baris
    df_input = pd.DataFrame([data.dict()])
    
    # One-hot encoding untuk input sama seperti training
    df_input = pd.get_dummies(df_input, columns=['komponen'])
    
    # Pastikan kolom sesuai dengan fitur model (tambah kolom yang kurang dengan nilai 0)
    for col in feature_cols:
        if col not in df_input.columns:
            df_input[col] = 0
            
    # Urutkan kolom sesuai urutan training
    df_input = df_input[feature_cols]
    
    # Prediksi probabilitas (Risk Score)
    prob = rf_model.predict_proba(df_input)[0][1] # Ambil probabilitas kelas 1 (gagal)
    risk_score_pct = round(prob * 100, 2)
    
    status = "AMAN"
    if risk_score_pct >= 75.0:
        status = "KRITIS"
    elif risk_score_pct >= 40.0:
        status = "WASPADA"
        
    return {
        "komponen": data.komponen,
        "ai_risk_score": f"{risk_score_pct}%",
        "status": status,
        "rekomendasi": "Segera jadwalkan Work Order" if status == "KRITIS" else "Lanjutkan pemantauan"
    }

# Untuk menjalankan server lokal:
# uvicorn main:app --reload
