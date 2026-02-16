# Task 2: Write and Append Data to a File

text1 = input("Enter text to write to the file: ")
with open("output.txt", "w") as fh:
    fh.write(text1 + "\n")
print("Data successfully written to output.txt.")
print()

text2 = input("Enter additional text to append: ")
with open("output.txt", "a") as fh:
    fh.write(text2)
print("Data successfully appended.")
print()

print("Final content of output.txt.")
with open("output.txt", "r") as fh:
    for i in fh.readlines():
        print(i, end = "")