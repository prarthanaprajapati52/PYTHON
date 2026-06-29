s="ABCDEF"
print(s[0])     #A
print(s[4])     #E
print(s[-3])    #D
print(s[-5])    #B

print(s[1:4])     #BCD
print(s[:3])      #ABC
print(s[3:])      #DEF
print(s[::-1])    #FEDCBA

#loop             #ABCDEF
for char in s:
    print(char)

#update str
s="aBCDEF"
s="A"+s[:1]
print(s)         #Aa

#delete str
s="ABC"
del s
#print(s)       error

#replace() method
s="ABCD EF"
s1="H"+s[1:]
s2=s.replace("ABC","abc")
print(s1)     #HBCD EF
print(s2)     #abcD EF

#length
s="GeeksforGeeks"
print(len(s))     #13

#upper case , lower case
s="Hello World"
print(s.upper())    #HELLO WORLD
print(s.lower())    #hello world

#strip , replace word
s="   ABC   "
print(s.strip())                      #ABC
s="Python is fun"
print(s.replace("fun","awesome"))     #Python is awesome

# +operator (concate)
s1="Hello "
s2="World"
print(s1+" "+s2)     #Hello  World

#repetition
s="Hello "
print(s*3)      #Hello Hello Hello 
