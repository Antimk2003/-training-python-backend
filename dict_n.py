dict_1 ={'a' : 1,'b':2,'c':3} 

print("set def values :",dict_1)
print("get values :",dict_1.values()) 
print("remove key : ",dict_1.pop('c'))  
print("get key : ",dict_1.get('a'))
print(dict_1)
print(dict_1.popitem())
print(type(dict_1))
print(dict_1.items())
print(dict_1.copy())

# set values
dict_2 = {'a','b','c'}

print(dict.fromkeys(dict_2,"value"))
dict_3 ={"d":5}
update = dict_2.update(dict_3)
print(dict_2)
