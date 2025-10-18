
import os

name = input("Enter the Name of the User:")
filename = name +  ".txt"

if os.path.exists(filename):
  os.remove(filename)
  print(f"The file '{filename}' already exists but i am deleting this file!")

f = open(filename, "w")
f.write(name)
f.close()
print(f"File '{filename}' new file create successfully!")