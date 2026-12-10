# f=open("file2.txt") #Output: Successfully opened file2.txt
# #f.read() #Output: Content of file2.txt
# print(f.read())
# f.close() #Output: Successfully closed file2.txt

# #Open file with statement. If you use with statement, you don't need to close the file explicitly. 
# # It will automatically close the file after the block of code is executed.

# with open("file2.txt") as f: #Output: Successfully opened file2.txt
#     print(f.read()) #Output: Content of file2.txt

# with open("file2.txt") as f: #Output: Successfully opened file2.txt
#     print(f.readline()) #Output: Content of first line of file2.txt

# with open("demofile.txt") as f: #Output: Successfully opened demofile.txt
#     print(f.readline()) #Output: Content of first line of demofile.txt line-by-line in a list format.
#     print(f.readline()) #Output: Content of second line of demofile.txt line-by-line in a list format.

with open("demofile.txt") as f:
    for x in f: #Output: Content of demofile.txt line-by-line in a list format.
        print(x) #Output: Content of demofile.txt line-by-line in a list format.
