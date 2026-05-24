name = 'jerry'
age = 30
c_age=str(age)
height = 175.5
is_student = False 
hobbies = ['reading', 'traveling', 'swimming']
address = {'street': '123 Main St', 'city': 'New York', 'zip': '10001'}

print(f'Name: {type(name)}')
print(f'Age: {type(c_age)}')
print(f'Height: {type(height)} cm')
print(f'Is Student: {type(is_student)}')
print(f'Hobbies: {type(hobbies)}')
print(f'Address: Street: {type(address["street"])}, City: {type(address["city"])}, ZIP: {type(address["zip"])}')