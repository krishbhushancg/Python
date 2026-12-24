# 24. Check a parcel
# Read the parcel IDs ready for collection into a set. Read one parcel ID on the next line. Print Ready if it is present or Pending otherwise.

# Input

# 701 703 707 709
# 705
# Output

# Pending

a={701 ,703, 707, 709}
b=705

if b in a:
    print("present")
else:
    print("pending")