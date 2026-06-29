element=[1,2,3,4,5]         #element=[1,2,-10] negative not allow
x=bytes(element)
#x[0]=100                    #modify not allow
for i in x:
    print(i,end=" ")       #end - print in same line
