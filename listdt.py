#using []
a=[1,2,3]
print(a)                   
b=["Apple","Banana"]
print(b)

c=[1,2,3,'apple',4.5]
print(c)

#repeated element
a=[2]*5
b=[0]*7
print(a)
print(b)

#repeate element in list
a=[1,2,2,"python"]
print(a[0]) #index-based
print(a)

#accesing element
a=[10,20,30]
print(a[0])
print(a[-1])

#adding element
a=[1,2]
print(a)
a.append(3)
print(a)

#insert()
a=[1,3]
a.insert(1,2)
print(a)

#extend()
a=[1,2]
a.extend([3,4])
print(a)

#updating element
a=[10,20,30,40,50]
a[1]=25
print(a)

#removing element
#remove()
a=[1,2,3]
a.remove(2)
print(a)

#pop()
a=[1,2,3]
a.pop()
print(a)

#del statement
a=[1,2,3]
del a[1]
print(a)

#clear()
a=[1,2,3]
a.clear()
print(a)

#loop
a=[10,20,30]
for x in a:
    print(x)

#nested list
a=[[1,2],[3,4]]
print(a[0])
print(a[1][0])

#index()
color=["red","green","blue"]
idx=color.index("red")
print(color)

#count()
votes=["yes","no","yes"]
total=votes.count("yes")
print(total)

#sort()
scores=[3,1,4,2]
scores.sort()
print(scores)

#reverse()
abc=['a','b','c']
abc.reverse()
print(abc)

#copy()
original=[1,2,3]
duplicate=original.copy()
print(original)
print(duplicate)


