try:
    file1=open('sample.txt','r')
    read_file=file1.readlines()
    for i in read_file:
         print(read_file)
    file1.close()
except FileNotFoundError:
    print("Error: The file sample.txt was not found.")
