fruits = ['apple', 'banana', 'orange']
colors = ['red', 'yellow', 'orange']
prices = [1.2, 0.5, 0.8]

for index, fruit in enumerate(fruits):
    print(index, fruit)

for fruit, color in zip(fruits, colors):
    print(fruit, color)

for index, (fruit, color, price) in enumerate(zip(fruits, colors, prices)):
    print(index, fruit, color, price)

enum_fruits = list(enumerate(fruits))
zipped_data = list(zip(fruits, colors, prices))
combined = list(enumerate(zip(fruits, colors)))

print(enum_fruits)
print(zipped_data)
print(combined)