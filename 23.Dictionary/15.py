data={'Sales': ['Asha', 'Ravi'], 'Tech': ['Mina', 'Ravi']}

new={}
for key,value in data.items():
    for i in value:
        if i not in new:
            new[i]=[]
        new[i].append(key)

for key,value in sorted(new.items()):
    print(f"{key}: {",".join(value)}")

        