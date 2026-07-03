# handling files in python

# opening a file and reading its content

file = open(r"C:\Users\YashikaGM\Downloads\Git-Commands.txt", "r") # open the file in read mode
content = file.read()
print(content)
file.close()

#opening a file and writing to it

file = open(r"C:\Users\YashikaGM\Downloads\Git-Commands.txt", "a") # open the file in append mode
file.write("\nThis is a new line added to the file.")
file.close()

#opening a file and reading its content line by line

file = open(r"C:\Users\YashikaGM\Downloads\Git-Commands (1).txt", "r") # open the file in read mode
for line in file:
    print(line.strip()) # strip() removes the newline character at the end of each line
file.close()

