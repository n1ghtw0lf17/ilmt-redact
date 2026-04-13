import pandas as pd
import os
import uuid

# --- CONFIGURATION ---
input_directory = 'C:/Users/<username>/Documents/ILMT-reports'  # Change this to your folder path
output_directory = './redacted_output'
mapping_file = 'name_mapping.csv'

# Ensure output directory exists
if not os.path.exists(output_directory):
    os.makedirs(output_directory)

# Global mapping dictionary { RealName: MaskedName }
name_map = {}
mask_counter = 1

def get_masked_name(real_name):
    """Returns a consistent masked name for a real server/computer name."""
    global mask_counter
    if pd.isna(real_name) or real_name == "":
        return real_name
    
    if real_name not in name_map:
        name_map[real_name] = f"ID_{mask_counter:04d}"
        mask_counter += 1
    return name_map[real_name]

# --- MAIN PROCESSING ---

print("Starting redaction process...")

for root, dirs, files in os.walk(input_directory):
    for file in files:
        if file.endswith('.csv'):
            file_path = os.path.join(root, file)
            print(f"Processing: {file_path}")
            
            # Load the CSV
            df = pd.read_csv(file_path)
            
            # 1. Redact IP Address (Total Hide)
            if 'IP Address' in df.columns:
                df['IP Address'] = '[REDACTED]'
            
            # 2. Mask Server Name and Computer (Consistent Hide)
            for col in ['Server Name', 'Computer']:
                if col in df.columns:
                    df[col] = df[col].apply(get_masked_name)
            
            # Create same subfolder structure in output
            relative_path = os.path.relpath(root, input_directory)
            target_folder = os.path.join(output_directory, relative_path)
            if not os.path.exists(target_folder):
                os.makedirs(target_folder)
            
            # Save the redacted file
            df.to_csv(os.path.join(target_folder, file), index=False)

# --- SAVE MAPPING ---
mapping_df = pd.DataFrame(list(name_map.items()), columns=['Real Name', 'Masked ID'])
mapping_df.to_csv(mapping_file, index=False)

print(f"\nDone! Redacted files are in: {output_directory}")
print(f"Mapping key saved to: {mapping_file}")
