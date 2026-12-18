# 10. Read a File Outside the Current Directory
# Assume the current working directory is project/files and marks.txt is inside project/data. Read and display the file using a relative path. The folders and file already exist.

# Input (project/data/marks.txt):

# 85
# 95
# Expected output:

# 85
# 95

f=open("./project/data/marks.txt","r",encoding="utf-8")

print(f.read())
f.close()