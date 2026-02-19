#Program for removing a folder ----we use---os.rmdir()
#Syntax==>>os.rmdir("Folder name")
#RemoveFolderEx1.py
import os
try:
    os.rmdir("KVR")
    print("Folder removed---verify")
except FileNotFoundError:
    print("Folder does not exist-")
except OSError:
    print("Ensure that folder must be empty")
