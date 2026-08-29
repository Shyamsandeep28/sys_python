# def greet():
#     print("welocme to python function")

# def greet_user(name):
#     print("welcome",name)


# greet_user("sandeep")
# greet_user("rahul")
# greet()


# def add_numbers(a,b):
#     result=a+b
#     print("sum=", result)

# add_numbers(10,20)
# add_numbers(40,60)

#********************** With return 


def add_numbers(a,b):
    result=a+b
    return result

result1=add_numbers(10,20)
print("sum=",result1)