import os

# Define the directory to scan
directory = '.'  # current directory, change this if needed

# Loop through all files in the directory
for filename in os.listdir(directory):
    if filename.endswith('.txt'):
        base = os.path.splitext(filename)[0]
        new_filename = base + '.sql'
        old_path = os.path.join(directory, filename)
        new_path = os.path.join(directory, new_filename)
        os.rename(old_path, new_path)
        print(f'Renamed: {filename} → {new_filename}')
