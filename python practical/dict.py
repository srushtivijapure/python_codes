#creating dictonary and accessing elements
d1={}
print(d1," is blank dictionary")

d2={1:"one",2:"two",3:"three"}
print(d2);

d3={3:"ghi",2:"def",1:"abc",4:"jkl"}
print(d3[2])

print(type(d3))

print("the length of dictonary d2 is",d2.__len__())

#update dictonary
d3[3]="xyz"
print(d3)

#deleting dictonary and its elements
'''d2.clear()
print(d2)'''

'''del d3[3]
print(d3)'''

'''d3.pop(3)'''


#looping through dictonary
for i in d3:
    print(i)

for key,value in d3.items():
    print(key,"=",value)

for key in d3.keys():
    print("key=",key)

for value in d3.values():
    print("value=",value)

for items in d3.items():
    print(items)

#sort dictonary
print(sorted(d3.keys()))
print(sorted(d3.values()))
print(sorted(d3.items()))

#reverse
print(sorted(d3.keys(),reverse=True))
print(sorted(d3.values(),reverse=True))
print(sorted(d3.items(),reverse=True))

#combine two dictnaries
print(d2|d3)

#find highest three values in dictonary
my_dict={"A":1,"B":2,"C":3,"D":4,"E":9,"F":8,"G":3,"H":4}
print("my_dict=",my_dict)

print("dict with highest three values")
print("keys:values")

x=list(my_dict.values())
d=dict()
x.sort(reverse=True)
x=x[:3]
for i in x:
    for j in my_dict.keys():
        if(my_dict[j]==i):
            print(str(j),":",str(my_dict[j]))






