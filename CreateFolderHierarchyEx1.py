#Program for creating a Folders hierarchy---os.makedirs()
#Syntax==>os.makedirs("Folders Hierarchy")
#CreateFolderHierarchyEx1.py
import os
try:
    os.makedirs("C:\\India\\Hyd\\Python\\rosh")
    print("Folder Hierarchy created ---Verify")
except FileExistsError:
    print("Folder Hierarchy already existed")