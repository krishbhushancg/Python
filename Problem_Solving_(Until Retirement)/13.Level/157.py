a=input("enter word: ")
n=""
for i in a:
    if i.isalnum():
        n+=i

print(n)