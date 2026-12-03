a={1,2,3,4}
b={2,3,5}
c={3,4,6}

res= (a&b)|(b&c)|(c&a)

final =res-(a&b&c)

print(final)