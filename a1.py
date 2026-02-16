file_read = open('Codingal.txt', 'r')
print("file in read mode...")
print(file_read.read())
file_read.close()

file_append = open('Codingal.txt', 'a')
print("file in append mode...")
file_append.write("I am 1 years old")
file_append.close()
