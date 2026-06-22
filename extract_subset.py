import subprocess
import os

def extract_subset(category, count=10):
    print(f"Extracting {count} samples for {category}...")
    try:
        # List files in category
        cmd_list = f'tar -tf VBL-VA001.zip | Select-String "VBL-VA001/{category}/" | select -first {count}'
        result = subprocess.run(["powershell", "-Command", cmd_list], capture_output=True, text=True)
        files = result.stdout.strip().split('\n')
        
        if not files or files[0] == '':
            print(f"No files found for {category}")
            return
        
        for f in files:
            f = f.strip()
            if f.endswith('/'): continue
            print(f"Extracting {f}")
            subprocess.run(["tar", "-xf", "VBL-VA001.zip", f])
            
    except Exception as e:
        print(f"Error extracting {category}: {e}")

if __name__ == "__main__":
    categories = ["normal", "bearing", "misalignment", "unbalance"]
    for cat in categories:
        extract_subset(cat, 15)
