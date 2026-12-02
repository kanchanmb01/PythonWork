import os

#To delete file
file_name="C:/SEED/fileLocationForPython/test1.txt"
try:
    if os.path.exists(file_name):
        os.remove(file_name)
        print("File has been successfully deleted")
except FileNotFoundError as e:
    print(f"Error - {e} - File NOt found")
