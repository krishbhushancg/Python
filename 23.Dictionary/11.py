a={'Asha': 82, 'Ravi': 95, 'Mina': 88}
highest=a['Asha']
name=""

for key,value in a.items():
    if value>highest:
        highest=value
        name=key

print(name,highest)

