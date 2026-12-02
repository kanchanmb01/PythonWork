with open(r"C:\SEED\fileLocationForPython\example.txt", "r+") as f:
    # Read the current content
    print("Before:", f.read())

    # Move pointer back to the beginning
    f.seek(0)

    # Overwrite part of the content
    f.write("Hello")

    # Move pointer again to read updated content
    f.seek(0)
    print("After:", f.read())
