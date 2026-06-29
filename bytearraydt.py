element=[1,2,3,4,5]
x=bytearray(element)
x[0]=100              #bytearray allow modification
for i in x:
    print(i,end=" ")
