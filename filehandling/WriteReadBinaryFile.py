#Handling binary file
try:
    f=open(r"C:\SEED\fileLocationForPython\numlist.bin","wb")
    num=[5,10,15,20,25]
    x=bytearray(num)
    f.write(x)
except FileNotFoundError:
    print("File Not found")
finally:
    f.close()

#open a binary file
f=open("numlist.bin","rb")
#Read lines
data=f.read()
#Display the data
print("Binary data",data)