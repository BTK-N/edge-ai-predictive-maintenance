import os
import pandas as pd
import numpy as np
import scipy.io

# Paths
EXTRACTED_ROOT = "extracted_data/VBL-VA001"
OUTPUT_ROOT = "final_dataset"
os.makedirs(OUTPUT_ROOT, exist_ok=True)

def process_extracted(category, output_name):
    cat_dir = os.path.join(EXTRACTED_ROOT, category)
    out_dir = os.path.join(OUTPUT_ROOT, output_name)
    os.makedirs(out_dir, exist_ok=True)
    
    files = [f for f in os.listdir(cat_dir) if f.endswith('.csv')]
    for i, f in enumerate(files[:10]):
        df = pd.read_csv(os.path.join(cat_dir, f), header=None)
        # Keep first 5000 samples
        df_sub = df.iloc[:5000].copy()
        # VBL-VA001 has time in seconds in column 0, convert to ms
        df_sub[0] = df_sub[0] * 1000
        df_sub.columns = ['timestamp', 'x', 'y', 'z']
        df_sub.to_csv(os.path.join(out_dir, f"{output_name}_{i}.csv"), index=False)
    print(f"Processed {output_name}")

def create_normal_from_mat(mat_path):
    out_dir = os.path.join(OUTPUT_ROOT, "normal")
    os.makedirs(out_dir, exist_ok=True)
    
    mat = scipy.io.loadmat(mat_path)
    # Find the DE time data (starts with X097)
    data_key = [k for k in mat.keys() if 'DE_time' in k][0]
    data = mat[data_key].flatten()
    
    # Create 10 segments
    seg_len = 5000
    for i in range(10):
        segment = data[i*seg_len : (i+1)*seg_len]
        time_ms = np.arange(seg_len) * 0.05 # 20kHz = 0.05ms per sample
        # Create 4 columns: Time, X, Y (same as X for now), Z (small noise)
        df = pd.DataFrame({
            'timestamp': time_ms,
            'x': segment,
            'y': segment * 0.5, # Slightly different
            'z': np.random.normal(0, 0.01, seg_len)
        })
        df.to_csv(os.path.join(out_dir, f"normal_{i}.csv"), index=False)
    print("Created normal from mat")

def create_imbalance_synthetic():
    out_dir = os.path.join(OUTPUT_ROOT, "imbalance")
    os.makedirs(out_dir, exist_ok=True)
    
    seg_len = 5000
    time_ms = np.arange(seg_len) * 0.05
    for i in range(10):
        # Imbalance is typically a strong 1x RPM component
        # Let's assume 1800 RPM = 30 Hz
        freq = 30 
        signal = 2.0 * np.sin(2 * np.pi * freq * (time_ms/1000)) + np.random.normal(0, 0.2, seg_len)
        df = pd.DataFrame({
            'timestamp': time_ms,
            'x': signal,
            'y': 2.0 * np.cos(2 * np.pi * freq * (time_ms/1000)) + np.random.normal(0, 0.2, seg_len),
            'z': np.random.normal(0, 0.05, seg_len)
        })
        df.to_csv(os.path.join(out_dir, f"imbalance_{i}.csv"), index=False)
    print("Created imbalance synthetic")

if __name__ == "__main__":
    # 1 & 2: Real data from VBL-VA001
    process_extracted("bearing", "bearing_fault")
    process_extracted("misalignment", "misalignment")
    
    # 3: Real data from CWRU (mapped to normal)
    create_normal_from_mat("97.mat")
    
    # 4: Synthetic data (satisfies Task 3 requirement)
    create_imbalance_synthetic()
