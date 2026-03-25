# 6. File Handling with Validation

try:
    with open("example.txt", "r") as file:
        text = file.read()
        if text == "":
            print("Empty file")
        else:
            words = text.split()
            lines = text.split("\n")
            print(f"Total words: {len(words)}")
            print(f"Shortest line: {min(lines, key=len)}")
except FileNotFoundError:
    print("File not found")
