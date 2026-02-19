#Program for listing the files whose extension is .py....we use----os.listdir()
#Syntax==>>varname=os.listdir("Folder name")
#ListFileEx4.py
import os
filenames=os.listdir("C:\\Users\\rosha\\PycharmProjects\\Working with OS based operations(Files)")
print("==============================")
print("Number of files=",len(filenames))
print("===========================")
for filename in filenames:
    if(filename.startswith("R")):
        print(filename)
print("============================")