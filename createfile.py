import os
with open("example.txt", "w") as file:
    file.write("Hello World!")
os.rename("example.txt","newfile.txt")
os.remove("example.txt")