f1 = str(input("Enter  text to write to the file : "))
with open("output.txt","w") as file1:

        writing_file= file1.write(f1 +"\n")

        print("Data successfully written to output.txt.\n")


f2 = str(input("Enter  additional text to append : "))
with open("output.txt","a") as file1:
 appending_file=file1.write(f2 + "\n")
print("Data successfully appended.\n")


with open("output.txt","r") as file1:
 print("Final content of output.txt:")
 print(file1.read())
 file1.close()



