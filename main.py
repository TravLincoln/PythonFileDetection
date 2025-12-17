# Python File Detection

# os provides a way for python to interact with the operating system
import os

# absolute file path
file_path = "stuff/test.txt"

if os.path.exists(file_path):
    print(f"The location '{file_path}' exists")

    if os.path.isfile(file_path):
        print("That is a file")
    elif os.path.isdir(file_path):
        print("That is a directory")

else:
    print("Location doesn't exist")
