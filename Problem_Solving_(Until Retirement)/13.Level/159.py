a=input("enter first word: ").lower().strip()
b=input("enter second word: ").lower().strip()

if sorted(a)==sorted(b):
    print(True)
else:
    print(False)