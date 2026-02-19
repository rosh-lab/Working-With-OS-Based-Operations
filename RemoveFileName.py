#Program for removing the file name---we use remove()
#Syntax==>>>os.remove(FileName)
#RemoveFileName.py===>>
import os
try:
    os.remove("kvr1.data.py")
    print("File removed---verify")
except  FileNotFoundError:
    print("File does not exist")