a=[10,20,30,40,50,20,21,23]
b=[]
an=len(a)
c=an-1
for i in a:
    b.insert(c,i)
    c-=1

print(b)
