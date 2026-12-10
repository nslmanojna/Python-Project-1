#Opening a file in write mode
f=open("file2.txt", "w") #Output: Successfully opened file2.txt
n= int(input("Enter list size: "))
l=[]
for i in range(1, n+1):
    l.append(input("Enter list element: "))
    l.append("\n")
f.writelines(l) #Output: Successfully written to file2.txt
f.close() #Output: Successfully closed file2.txt