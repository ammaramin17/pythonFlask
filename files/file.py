# file1=open("textfile.txt","r")
# fileContents=file1.readlines()
# print(fileContents)
# file1.close()
with open("textfile.txt","a") as file:
    file.write("\nthis is also written")
