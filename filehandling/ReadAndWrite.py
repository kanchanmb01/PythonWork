#Read the data from one file and write into another file.
fp=""
try:
     #Read the data from ReadFile.txt
     fp=open(r"C:\SEED\fileLocationForPython\ReadFile.txt","r")
     lines=fp.readlines()
     #Display the data
     print(lines)

     #Write the data in WriteFile.txt
     fp=open(r"C:\SEED\fileLocationForPython\WriteFile.txt","w")
     fp.writelines(lines)
     print("After writing contents")
     fp=open(r"C:\SEED\fileLocationForPython\WriteFile.txt","r")
     contents = fp.read()
     #Display the contents
     print(contents)
except FileNotFoundError:
     print("Check the file path")
finally:
    fp.close()