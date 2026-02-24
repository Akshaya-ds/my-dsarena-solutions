a=input().split()
i=0
j=len(a)-1
while i<j:
    a[i],a[j]=a[j],a[i]
    i+=1
    j-=1
for x in a:
    print(x,end=" ")
