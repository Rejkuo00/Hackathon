import pandas as pd
import numpy as np
import random
import os

def generate_dummy_maintenance_data(num_records=1000):
    np.random.seed(42)
    random.seed(42)
    
    data = []
    komponen_list = [
        {"nama": "Ban Belakang HD", "hm_maks": 3000, "failure_prob_base": 0.05},
        {"nama": "Filter Hidrolik", "hm_maks": 500, "failure_prob_base": 0.02},
        {"nama": "Oli Mesin", "hm_maks": 250, "failure_prob_base": 0.01},
        {"nama": "Fuel Filter", "hm_maks": 500, "failure_prob_base": 0.03},
    ]
    
    for _ in range(num_records):
        komp = random.choice(komponen_list)
        
        # Umur komponen saat ini (0 sampai HM Maks)
        hm_sisa_pct = np.random.uniform(0, 1.2) # Bisa over-used
        hm_sisa = int(komp['hm_maks'] * (1 - hm_sisa_pct))
        
        # Intensitas operasi (1 = normal, 2 = berat, 3 = ekstrem)
        intensity = np.random.choice([1, 2, 3], p=[0.6, 0.3, 0.1])
        
        # Histori kerusakan sejenis (0-3 kali dalam setahun terakhir)
        failure_history = np.random.choice([0, 1, 2, 3], p=[0.7, 0.2, 0.08, 0.02])
        
        # Label: Apakah komponen gagal/rusak dalam 7 hari ke depan?
        # Probabilitas naik jika hm_sisa sangat sedikit atau negatif, intensitas tinggi, dan histori buruk
        risk_score = komp['failure_prob_base']
        if hm_sisa_pct > 0.8: risk_score += 0.4
        if hm_sisa_pct > 1.0: risk_score += 0.3 # Sudah lewat batas
        if intensity == 3: risk_score += 0.15
        if failure_history > 1: risk_score += 0.1
        
        is_failure = 1 if random.random() < risk_score else 0
        
        data.append({
            "komponen": komp['nama'],
            "hm_maks": komp['hm_maks'],
            "hm_sisa_persen": round(hm_sisa_pct, 2),
            "operating_intensity": intensity,
            "failure_history_count": failure_history,
            "target_is_failure": is_failure
        })
        
    df = pd.DataFrame(data)
    
    output_path = os.path.join(os.path.dirname(__file__), 'maintenance_data.csv')
    df.to_csv(output_path, index=False)
    print(f"Dataset simulasi berhasil dibuat di: {output_path}")
    print(df.head())

if __name__ == "__main__":
    generate_dummy_maintenance_data()
