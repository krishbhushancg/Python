# 20. Count repeated scans
# Read the barcode numbers scanned at a counter. Use a set to count scans after the first scan of each barcode. Three scans of one barcode count as two repeats.

# Input

# 10 20 10 10 30 20
# Output

# Repeat scans = 3


a={10 ,20 ,10 ,10 ,30 ,20}

print("repeat scans:",len(a))