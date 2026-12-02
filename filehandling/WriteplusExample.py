# Open file in w+ mode
with open(r"C:\SEED\fileLocationForPython\example1.txt", "w+") as f:
    # Write new content
    f.write("Learning Python file handling!")

    # Move pointer back to the beginning
    f.seek(0)

    # Read the content we just wrote
    print(f.read())
