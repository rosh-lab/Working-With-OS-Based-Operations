#Program for renaming a file ---we use---os.rename()
#Syntax==>>os.rename("old file name","New file name")
#RenameFileEx1.py
import os
try:
    os.rename("kvr.png.py","rosh.png")
    print("File name renamed---verify")
except FileNotFoundError:
    print("File name does not exist")