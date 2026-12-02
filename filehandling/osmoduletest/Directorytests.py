import os

#To check current working diectory
current_dir=os.getcwd()
print("Cuurent working directory is :",current_dir)

print("----------------------------------------------------")

#Create directory
path="C:/SEED/fileLocationForPython/TestDirectory"
try:
    os.mkdir(path)
    print("Successfully created directory:",path)
except OSError as error:
    print("Error in creating directory:",error)

print("----------------------------------------------------")

#List directories and files
path="C:/SEED/fileLocationForPython"
dir_list = os.listdir(path)
print("Files and directories present:",dir_list)

print("----------------------------------------------------")