# 15. Append Without Joining Lines
# Append a new message to diary.txt without overwriting existing content. If the existing file is non-empty and its last line does not end with a newline, insert a newline before the new message. If the file is empty or missing, write the message without a leading blank line. Use reading and appending modes; for the missing-file case, you may first open and close the file in append mode to create it.

# Input (diary.txt, no newline after the last line):

# Day 1: Learned Python
# New message: Day 2: Learned file handling

# Expected file content:

# Day 1: Learned Python
# Day 2: Learned file handling

f = open("diary.txt", "a")
f.close()

f = open("diary.txt", "r")

data = f.read()
f.close()

message = input("Enter new message: ")

f = open("diary.txt", "a")

if data != "" and data[-1] != "\n":
    f.write("\n")

f.write(message + "\n")

f.close()