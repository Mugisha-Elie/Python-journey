fruits = ['mango', 'apple', 'banana']
print(fruits)

fruits.append("orange")
print(fruits)

fruits.insert(2, "kiwi")
print(fruits)

# del fruits[1]
# print(fruits)

# print(fruits.pop())
# fruits.sort()

print(fruits)

numberss = [4,3,2,7,1,10, 0]
numberss.sort(reverse=True)
print(numberss)

print(fruits)
print(sorted(fruits))

message = 'programming'
# print(message[::-1])
messageList = list(message)
messageList.reverse()
print("".join(messageList))

for fruit in fruits:
    print(fruit)

for value in range(1, 5):
    print(value)

numbers = list(range(1, 10))
print(numbers)

even_numbers = list(range(2, 11, 2))
print(even_numbers)

odd_numbers = list(range(1, 11, 2))
print(odd_numbers)

even_squares = []

for num in even_numbers:
    num = num ** 2
    even_squares.append(num)
print(even_squares)

digits = list(range(1, 11))
print(max(digits))
print(min(digits))
print(sum(digits))

squares = [value ** 2 for value in range(1, 11)]
print(squares)

threes = []
for val in range(3, 31, 3):
    threes.append(val)
print(threes)

fruitcopy = fruits[:]
print(fruitcopy)