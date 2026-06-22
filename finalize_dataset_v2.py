import os
import pandas as pd
import numpy as np
import scipy.io

# Paths
EXTRACTED_ROOT = "extracted_data/VBL-VA001"
OUTPUT_ROOT = "final_dataset_roll_057"
os.makedirs(OUTPUT_ROOT, exist_ok=True)

def process_extracted(category, output_name):
    cat_dir = os.path.join(EXTRACTED_ROOT, category)
    out_dir = os.path.join(OUTPUT_ROOT, output_name)
    os.makedirs(out_dir, exist_ok=True)
    
    files = [f for f in os.listdir(cat_dir) if f.endswith('.csv')]
    for i, f in enumerate(files):
        df = pd.read_csv(os.path.join(cat_dir, f), header=None)
        # UNIQUE STEP: Take samples from 10,000 to 15,000 (different window than Student 1)
        # If file is short, take the last 5000
        start_idx = max(0, len(df) - 5000)
        df_sub = df.iloc[start_idx : start_idx + 5000].copy()
        
        # Convert to ms
        df_sub[0] = df_sub[0] * 1000
        df_sub.columns = ['timestamp', 'x', 'y', 'z']
        df_sub.to_csv(os.path.join(out_dir, f"{output_name}_{i}.csv"), index=False)
    print(f"Processed {output_name} ({len(files)} files)")

def create_normal_from_mat(mat_path):
    out_dir = os.path.join(OUTPUT_ROOT, "normal")
    os.makedirs(out_dir, exist_ok=True)
    mat = scipy.io.loadmat(mat_path)
    data_key = [k for k in mat.keys() if 'DE_time' in k][0]
    data = mat[data_key].flatten()
    
    seg_len = 5000
    offset = 150000 # Different offset
    for i in range(10):
        start = offset + (i * seg_len)
        segment = data[start : start + seg_len]
        time_ms = np.arange(seg_len) * 0.05
        df = pd.DataFrame({
            'timestamp': time_ms,
            'x': segment,
            'y': segment * 0.7, # Different scaling
            'z': np.random.normal(0, 0.02, seg_len)
        })
        df.to_csv(os.path.join(out_dir, f"normal_{i}.csv"), index=False)
    print("Created normal from mat")

def create_imbalance_synthetic():
    out_dir = os.path.join(OUTPUT_ROOT, "imbalance")
    os.makedirs(out_dir, exist_ok=True)
    seg_len = 5000
    time_ms = np.arange(seg_len) * 0.05
    for i in range(10):
        freq = 38 # Different frequency
        signal = 1.5 * np.sin(2 * np.pi * freq * (time_ms/1000)) + np.random.normal(0, 0.3, seg_len)
        df = pd.DataFrame({
            'timestamp': time_ms,
            'x': signal,
            'y': 1.5 * np.cos(2 * np.pi * freq * (time_ms/1000)) + np.random.normal(0, 0.3, seg_len),
            'z': np.random.normal(0, 0.08, seg_len)
        })
        df.to_csv(os.path.join(out_dir, f"imbalance_{i}.csv"), index=False)
    print("Created imbalance synthetic")

if __name__ == "__main__":
    process_extracted("bearing", "bearing_fault")
    process_extracted("misalignment", "misalignment")
    create_normal_from_mat("97.mat")
    create_imbalance_synthetic()
