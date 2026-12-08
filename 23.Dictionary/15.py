data={'Sales': ['Asha', 'Ravi'], 'Tech': ['Mina', 'Ravi']}





new = {}

for dept in data:
    for emp in data[dept]:
        if emp not in new:
            new[emp] = []
        new[emp].append(dept)

for emp in sorted(new):
    print(emp + ": " + ", ".join(new[emp]))