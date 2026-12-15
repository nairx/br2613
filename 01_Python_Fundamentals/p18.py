# def add(a,b):
#     print(a+b)

# add(4,5)

# def add(a,b):
#     return a+b

# result = add(4,5) #positional argument
# print(result)

# def add(a,b):
#     return a+b

# result = add(b=4,a=5)  #keyword argument
# print(result)


# def add(a,b,c):
#     return a+b+c

# result = add(9,7,c=4) 
# print(result)


# def add(a=0,b=0,c=0):  #default argument
#     return a+b+c

# result = add(9,4) 
# print(result)


# def add(*args):  
#     print(args)
#     return sum(args)

# result = add(9,5,6,7,8,9) 
# print(result)


# def add(**kwargs):  
#     print(kwargs)
#     return sum(kwargs.values())

# result = add(a=1,b=6,c=2,d=5)
# print(result)

def add(*args,**kwargs):  
    return sum(args)+sum(kwargs.values())

result = add(6,7,8,a=8,b=9)
print(result)


