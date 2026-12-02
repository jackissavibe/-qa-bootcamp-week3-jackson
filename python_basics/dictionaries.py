# a dictionary is a collection which is unmarked , uchangeable and indexed

#create dict
person ={
    'first_name':'Jackson',
    'last_name':'Gachenga',
    'age': 30
 }   
print (person, type(person))

#getvalue
print(person['first_name'])
print(person.get('last_name'))

#Add key/value
person['phone'] = '0712345678'

#get dict keys
print(person.keys())

#get dict items
print(person.items())

#copy dict
person2 = person.copy()
person2['city'] = 'Nairobi'

#delete item
del(person['age'])
person.pop('phone')

#clear
person.clear()

#Get length
print(len(person2))

#list of dict
people = [
    {'name':'Maryphin', 'age':22},
    {'name':'sharon', 'age':25}
]
print(people)

