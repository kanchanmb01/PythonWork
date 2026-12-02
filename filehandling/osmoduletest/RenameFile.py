import os
#Rename the file
file_name="C:/SEED/fileLocationForPython/text3.txt"
try:
    os.rename(file_name,"newinfo3.txt")
    print("File renamed successfully")
except FileNotFoundError:
    print("File not found")
