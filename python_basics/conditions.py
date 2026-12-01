#if/elif satements are used to decide to do something based on something being true or false

x = 10
y = 10 

#cmparison operators(==, !=, <, > >=, <=)-used to compare values

#simple if
# if x > y:
#     print(f'{x} is greater than{y}')

# #if/else
# if x > y:
#     print(f'{x} is greater than{y}')
# else:
#     print(f'{y} is greater than{x}' ) 

#elif   
# if x > y:
#     print(f'{x} is greater than{y}')
# elif x==y:
#     print(f'{x} is equa l to{y}')
# else:
#     print(f'{y} is greater than{x}' )   

#nested if
# if x > 2:
#     if x <= 10:
#        print(f'{x} is greater than 2 and less than or equal to 10 ')

#logical operators(and, or, not)
#and
# if x > 2 and x <=10:
#     print(f'{x} is greater than 2 and less than or equal to 10 ')
# #0r
# if x > 2 or x <=10:
#     print(f'{x} is greater than 2 or less than or equal to 10 ')  

#not
if not(x==y):
    print(f'{x} is not equal to{y}')