#Program for creating a Create a folder---we use mkdir()
#Syntax===>>os.mkdir("Folder name") #NOte ===>Folder(Does not occupy the space in hard-disk) name is nothing but a file name
#CreateFolderEx1.py
import os
try:
    os.mkdir("Kvr")
    print("Folder created ---Verify")
except FileExistsError:
    print("Folder already existed")
except FileNotFoundError:
    print("Plz ensure there must exist root folder.")