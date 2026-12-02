fp=""
try:
     fp=open(r"C:\SEED\fileLocationForPython\info1.txt","a")
     fp.write("Adding contents3")
     fp.write(",contents4")

     fp=open(r"C:\SEED\fileLocationForPython\info1.txt","r")
     content=fp.read()
     print("File content after writing")
     print(content)
except FileNotFoundError:
     print("File Not found")
finally:
     fp.close()
