# Q5. Total Marks
# Store the marks of five subjects in a dictionary. Using values(), find the total, average, highest and lowest marks.

a={"maths":34,"english":56,"sst":32,"science":98}

total=0
for i in a.values():
    total+=i

average=total/len(a)
lowest=min(a.values())
highest=max(a.values())

print("total",total,"average",average,"lowest",lowest,"highest",highest)