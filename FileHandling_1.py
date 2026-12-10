#Opening a file in read mode
f=open("file1.txt") #Output: Successfully opened file1.txt
f=open("file1.txt") #Output:#FileNotFoundError: [Errno 2] No such file or directory: 'file1.txt' , If file not exists.

#File properties
f=open("file1.txt", encoding="utf-8") #Output: Successfully opened file1.txt
print(f.name) #Output: file1.txt
print(f.mode) #Output: r
print(f.readable()) #Output: True
print(f.writable()) #Output: False
print(f.closed) #Output: False
print(f.encoding) #Output: UTF-8
print(f.fileno()) #Output: 3
print(f.write_through) #Output: False
f.close() #Output: Successfully closed file1.txt



