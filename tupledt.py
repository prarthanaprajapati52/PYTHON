tup=()
print(tup)

#using string
tup=('Geeks','for')
print(tup)

#using list
li=[1,2,3,4,5]
print(tuple(li))

#using built-in function
tup=tuple('Geeks')
print(tup)

#loop
t=(10,'kscpac',10.20)
#t[0]=100     #modify not possible
for i in t:
    print(i ,end=" ")

#accessing tuple
print()
tup=tuple("Geeks")
print(tup[0])
print(tup[1:4])
print(tup[:3])

#tuple unpacking
tup=("Geeks","For","Geeks")

#this line unpack value of tuple
a,b,c=tup
print(a)
print(b)
print(c)

tup=(1,2,3,4,5)

a,b,c,d,e=tup
print(a)
print(b)
print(c)
print(d)
print(e)

#concat
tup1=(0,1,2,3)
tup2=('Geeks','For','Geeks')
tup3=tup1+tup2
print(tup3)

tup=tuple("kamanisciencecollege")
print(tup[0])
print(tup[1:12:2])
print(tup[0:10:3])
print(tup[3:])
print(tup[1:15:6])
print(tup[10:0:-1])
print(tup[15:0:-2])

#output
"""
()
('Geeks', 'for')
(1, 2, 3, 4, 5)
('G', 'e', 'e', 'k', 's')
10 kscpac 10.2
G
('e', 'e', 'k')
('G', 'e', 'e')
Geeks
For
Geeks
1
2
3
4
5
(0, 1, 2, 3, 'Geeks', 'For', 'Geeks')
 
k
('a', 'a', 'i', 'c', 'e', 'c')
('k', 'a', 's', 'e')
('a', 'n', 'i', 's', 'c', 'i', 'e', 'n', 'c', 'e', 'c', 'o', 'l', 'l', 'e', 'g', 'e')
('a', 'c', 'c')
('n', 'e', 'i', 'c', 's', 'i', 'n', 'a', 'm', 'a')
('l', 'c', 'c', 'e', 'c', 'i', 'a', 'a')
"""
