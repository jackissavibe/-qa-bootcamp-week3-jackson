#a function is a block of code that runs when it is called
#create function
def sayHello(name):
      print(f'Hello{name}')
sayHello('Jack')

#return valuues
def getSum(num1, num2):
      total=num1 + num2
      return total

print(getSum(3 , 4))

#a lambda function is a small nonymous function
getSum = lambda num1, num2: num1+ num2
print(getSum(10, 3))