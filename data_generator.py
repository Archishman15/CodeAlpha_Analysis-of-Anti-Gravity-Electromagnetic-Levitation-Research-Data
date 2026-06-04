import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

def generate_data(num_records=1000, random_state=42):
    np.random.seed(random_state)
    random.seed(random_state)
    
    # Material Types
    materials = ['Superconductor', 'Diamagnetic', 'EM Coil']
    
    # Locations
    locations = ['Lab_Alpha_Houston', 'Lab_Beta_Geneva', 'Lab_Gamma_Tokyo']
    
    # Generate Base Columns
    data = {
        'Experiment_ID': [f"EXP_{i:04d}" for i in range(1, num_records + 1)],
        'Gravitational_Force_N': np.random.normal(loc=9.8, scale=0.5, size=num_records),
        'Magnetic_Flux_Density_T': np.random.uniform(low=0.1, high=5.0, size=num_records),
        'Power_Consumption_W': np.random.normal(loc=1500, scale=300, size=num_records),
        'Temperature_Variance_K': np.random.exponential(scale=5.0, size=num_records),
        'Material_Type': [random.choice(materials) for _ in range(num_records)],
        'Lab_Location': [random.choice(locations) for _ in range(num_records)],
        'Researcher_ID': [f"RES_{random.randint(100, 150)}" for _ in range(num_records)],
    }
    
    df = pd.DataFrame(data)
    
    # Generate Timestamps
    start_date = datetime(2023, 1, 1)
    df['Timestamp'] = [start_date + timedelta(days=random.randint(0, 365), hours=random.randint(0, 23)) for _ in range(num_records)]
    
    # Introduce Relationships
    # Altitude depends on Magnetic Flux, Material, and inversely on Gravity
    altitude = (df['Magnetic_Flux_Density_T'] * 2.5) / df['Gravitational_Force_N']
    
    # Material bonuses
    bonuses = {'Superconductor': 3.0, 'EM Coil': 1.5, 'Diamagnetic': 0.5}
    altitude += df['Material_Type'].map(bonuses)
    
    # Noise
    altitude += np.random.normal(0, 0.2, num_records)
    df['Altitude_of_Levitation_m'] = altitude
    
    # Success label depends on Altitude and Temperature Variance
    # High temp variance = higher chance of failure
    prob_success = 1 / (1 + np.exp(-(df['Altitude_of_Levitation_m'] - 2.0))) # Sigmoid based on altitude
    prob_success -= df['Temperature_Variance_K'] * 0.02 # Temp penalty
    prob_success = np.clip(prob_success, 0.1, 0.9)
    df['Experiment_Status'] = [np.random.choice(['Success', 'Failure'], p=[p, 1-p]) for p in prob_success]
    
    # Inject Data Quality Issues (Phase 2 requirement)
    
    # 1. Missing Values
    # 5% missing in Power_Consumption_W
    df.loc[df.sample(frac=0.05, random_state=random_state).index, 'Power_Consumption_W'] = np.nan
    
    # 5% missing in Magnetic_Flux_Density_T
    df.loc[df.sample(frac=0.05, random_state=random_state+1).index, 'Magnetic_Flux_Density_T'] = np.nan
    
    # 2. Incorrect Data Types
    # Convert Timestamp to string with some inconsistent formats
    df['Timestamp'] = df['Timestamp'].dt.strftime('%Y-%m-%d %H:%M:%S')
    df.loc[df.sample(frac=0.02, random_state=random_state+2).index, 'Timestamp'] = 'Unknown'
    
    # 3. Outliers in Gravitational Force
    # Introduce extremely high/low gravity readings
    df.loc[df.sample(n=10, random_state=random_state+3).index, 'Gravitational_Force_N'] = np.random.uniform(50, 100, 10)
    df.loc[df.sample(n=10, random_state=random_state+4).index, 'Gravitational_Force_N'] = np.random.uniform(0.1, 1.0, 10)
    
    # 4. Duplicates
    # Duplicate 20 rows
    duplicates = df.sample(n=20, random_state=random_state+5)
    df = pd.concat([df, duplicates], ignore_index=True)
    
    # Shuffle dataset
    df = df.sample(frac=1, random_state=random_state).reset_index(drop=True)
    
    return df

if __name__ == "__main__":
    df = generate_data()
    df.to_csv("raw_antigravity_data.csv", index=False)
    print("Synthetic dataset generated and saved to 'raw_antigravity_data.csv'.")
    print(f"Shape: {df.shape}")
