#Program for renaming a folder ---we use---os.rename()
#Syntax==>>os.rename("old folder name","New folder name")
#RenameFolderEx1.py
import os
try:
    os.rename("Renamed Hyd","HYD")
    print("Folder renamed---verify")
except FileNotFoundError:
    print("Folder name does not exist")