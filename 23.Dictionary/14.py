a={'tea': 40, 'coffee': 80, 'juice': 60, 'water': 20}

target=60

for key,value in a.items():
    if value>=target:
        print(key)