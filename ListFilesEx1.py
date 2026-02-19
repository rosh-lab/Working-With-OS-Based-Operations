#Program for listing the files....we use----os.listdir()
#Syntax==>>varname=os.listdir("Folder name")
#ListFileEx1.py
import os
filenames=os.listdir("C:\\Users\\rosha\\PycharmProjects\\Working with OS based operations(Files)")
print("==============================")
print("Number of files=",len(filenames))
print("===========================")
for filename in filenames:
    print(filename)
print("============================")