# 1. Writing to a Text File
with open("example1.txt", "w") as file:
    file.write("Hello, this is a simple file write example.")

# 2. Reading from a Text File
with open("example1.txt", "r") as file:
    content = file.read()
    print("Content of example1.txt:")
    print(content)

# 3. Appending to a File
with open("example1.txt", "a") as file:
    file.write("\nThis is an appended line.")

# 4. Reading Line by Line
with open("example1.txt", "r") as file:
    print("\nReading file line by line:")
    for line in file:
        print(line.strip())

# 5. Using 'if' to Check File Content
with open("example1.txt", "r") as file:
    content = file.read()
    if "appended" in content:
        print("\nThe word 'appended' was found.")

# 6. Using 'try-except' for File Not Found
try:
    with open("nonexistent.txt", "r") as file:
        content = file.read()
except FileNotFoundError:
    print("\nThe file does not exist.")
