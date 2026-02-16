# Task 1: Read a File and Handle Errors

try:
    with open("sample.txt", "r") as fh:
        raw_line1 = fh.readline()
        line1 = raw_line1.rstrip()
        print("Line 1:", line1)
        raw_line2 = fh.readline()
        line2 = raw_line2.rstrip()
        print("Line 2:", line2)
except FileNotFoundError:
    print("Error: The file 'sample.txt' was not found.")