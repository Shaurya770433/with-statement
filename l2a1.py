with open ('Zfile.txt', 'w') as file:
    file.write("Hi! I am Shaurya")
file.close()

with open ('Zfile.txt', 'r') as file:
    data = file.readlines()
    print("Words in the file are......")
    for line in data:
        word = line.split()
file.close()
