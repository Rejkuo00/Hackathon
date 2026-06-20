import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score
import pickle
import os

def train_and_save_model():
    data_path = os.path.join(os.path.dirname(__file__), 'maintenance_data.csv')
    if not os.path.exists(data_path):
        print("Dataset belum ada. Jalankan generate_dataset.py terlebih dahulu.")
        return

    df = pd.read_csv(data_path)
    
    # Feature Engineering sederhana
    # Konversi label kategori menjadi one-hot encoding
    df = pd.get_dummies(df, columns=['komponen'])
    
    X = df.drop('target_is_failure', axis=1)
    y = df['target_is_failure']
    
    # Simpan nama kolom fitur untuk dipakai di API nanti
    feature_columns = list(X.columns)
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Inisiasi dan Train Random Forest
    rf_model = RandomForestClassifier(n_estimators=100, max_depth=5, random_state=42)
    rf_model.fit(X_train, y_train)
    
    # Evaluasi
    y_pred = rf_model.predict(X_test)
    print("Akurasi Model:", accuracy_score(y_test, y_pred))
    print("\nLaporan Klasifikasi:\n", classification_report(y_test, y_pred))
    
    # Simpan model dan fitur ke pickle
    model_output = os.path.join(os.path.dirname(__file__), 'rf_model.pkl')
    with open(model_output, 'wb') as f:
        pickle.dump({'model': rf_model, 'features': feature_columns}, f)
        
    print(f"Model berhasil disimpan di: {model_output}")

if __name__ == "__main__":
    train_and_save_model()
