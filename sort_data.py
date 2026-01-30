import os
import shutil

# 1. Define your paths (Change these to match your computer)
raw_data_path = 'raw_data'
output_base = 'dataset'

# 2. Create the target folders
categories = {
    '0': '1st_degree',
    '1': '2nd_degree',
    '2': '3rd_degree'
}

for cat in categories.values():
    os.makedirs(os.path.join(output_base, cat), exist_ok=True)

# 3. Loop through the files and move them
files = os.listdir(raw_data_path)

for file in files:
    if file.endswith('.txt'):
        txt_path = os.path.join(raw_data_path, file)
        img_name = file.replace('.txt', '.jpg') # or .png depending on the dataset
        img_path = os.path.join(raw_data_path, img_name)

        if os.path.exists(img_path):
            with open(txt_path, 'r') as f:
                content = f.readline()
                if content:
                    class_id = content.split()[0] # Gets the '0', '1', or '2'
                    
                    if class_id in categories:
                        dest_folder = os.path.join(output_base, categories[class_id])
                        shutil.copy(img_path, dest_folder)

print("Success! Your images are now organized in the 'dataset' folder.")