'''file = open("my_file1.txt", "r")
count = 0

for line in file:
    words = line.split()
    count += len(words)
    
file.close()
print("total words: ", count)'''


# Program to count the total number of words in a text file

count = 0

# Open the file with UTF-8 encoding to avoid decoding errors
with open("my_file1.txt", "r", encoding="utf-8") as file:
    for line in file:
        words = line.split()
        count += len(words)

print("Total words:", count)
