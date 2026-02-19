#Program for listing the files whose extension is .py....we use----os.listdir()
#Syntax==>>varname=os.listdir("Folder name")
#ListFileEx2.py
import os
filenames=os.listdir("C:\\Users\\rosha\\PycharmProjects\\Working with OS based operations(Files)")
print("==============================")
print("Number of files=",len(filenames))
print("===========================")
nop=0
for filename in filenames:
    if(filename.endswith(".py")):
        print(filename)
        nop=nop+1
print("=================================")
print("Number of Python files=",nop)
print("============================")