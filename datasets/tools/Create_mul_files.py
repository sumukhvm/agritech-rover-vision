import os

# Set the base file name and extension
base_filename = "g_l_b"
file_extension = ".txt"

# Set the number of files to create
num_files = 1076

# Specify the directory where you want to create the files
directory = r"D:\IIIT-B\Agritech_Project\DATA\Grape\l"

# Create the specified number of files
for i in range(1, num_files + 1):
    filename = f"{base_filename} ({i}){file_extension}"
    filepath = os.path.join(directory, filename)

    with open(filepath, 'w') as file:
        file.write("3 0.500185 0.500000 0.999630 1.000000")

print(f"{num_files} files created successfully.")
