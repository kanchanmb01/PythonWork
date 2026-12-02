#absolute path
#read entire text file and display its content.
fp=""
try:
    fp=open(r"C:\SEED\fileLocationForPython\newinfo1.txt","r")
    print(fp.read())
except FileNotFoundError:
    print("Please check the path")
finally:
    fp.close()