names = ['grant', 'lily', 'julia', 'lauren']
ages = [22, 15, 17]

for i, (name, age) in enumerate(zip(names, ages)):
    print(i, name, age)