str=input()
print(str)

#two number from user arithmetic op..
a=input("enter n1:")
b=input("enter n2:")
add=int(a)+int(b)
print("add is",add)


#area of circul
r=float(input("enter radius:"))
ans=3.14*r*r
print("area of circul:=",ans)


#two number from keyword
x=int(input("enter first num"))
y=int(input("enter second num"))
print("the sum of {0} and {1} is {2}".format(x,y,x+y))
print("the multi of {0} and {1} is {2}".format(x,y,x*y))
print("the sub of {0} and {1} is {2}".format(x,y,x-y))
print("the div of {0} and {1} is {2}".format(x,y,x/y))

#split()
var1,var2,var3=[int(x) for x in input("enter three number:").split(",")]
print("sum=",var1+var2+var3)
