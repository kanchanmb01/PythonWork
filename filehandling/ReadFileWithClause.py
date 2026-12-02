line=""
try:
    with open(r'C:\SEED\fileLocationForPython\ReadFile.txt','r') as fp:
     line=fp.readline()
     print(line)
except FileNotFoundError:
   print("File not found")


                     