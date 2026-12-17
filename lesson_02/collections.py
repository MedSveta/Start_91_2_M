# ========collections==============
fruits = ['apple', 'orange', 'banana', 'kiwi']  # list(список)
colors = ('red', 'blue')  # tuple(кортеж)
student = {"name": "Sveta", "age": 17, "price": 18.65}  # dict(словарь)
score = {2, 8, 5, 0, 3, 7, 3, 2}  # set(множество) уникальные# значения

# =========list(список)==============
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
mix = ["str", 78, True, 78.90]
empty_list = []
print(numbers)
print(mix)
print(empty_list)
print(len(numbers))

print(numbers[4])
print(numbers[::-1])
print(numbers[-1])

mix.append("str2")
print(mix)
mix[2] = False
print(mix)
mix.insert(2, "true")
print(mix)
mix.remove("str2")
print(mix)
last = mix.pop()
print(last)
print(mix)

scores = [8, 0, 3, 6, 2, 6, 0, 4]
print(sorted(scores))
print(scores)
print(sorted(scores, reverse=True))
print(min(scores), max(scores), sum(scores))
print("2 in scores:", 2 in scores)
print("10 in scores:", 10 in scores)

scores.sort()
print(scores)

for fruit in fruits:
    print("I have a fruit: ", fruit)

for index, fruit in enumerate(fruits, start=1):
    print(f"{index}: {fruit}")

# ==============tuple(кортеж)==========
single = (10,)
print(type(single))
anther_tuple = 1, 2, 3
print(type(anther_tuple))
print(type(10))

print(anther_tuple[2])
print(anther_tuple[-1])
print(len(anther_tuple))

# anther_tuple[0] = 40 при добавлении элемента получим ошибку
# TypeError: 'tuple' object does not support item assignment
point = (10, 20, 30)
x, y, z = point
print(f"x : {x}, y : {y}, z : {z}")


def min_max(values):
    return min(values), max(values)


low, high = min_max([89, 0, 45, 109, 4])
print(f"min: {low}, max: {high}")
print(type(low))

# ============dict(словарь)===============
person = {"name": "Sveta", "age": 17, "city": "Limassol"}
empty_dict = {}
print(person)
print(len(person))
print(person["city"])
# print(person["cita"])
print(person.get("cita"))
print(person.get("cita", "not-found key"))
print(person.get("city", "not-found key"))

person["email"] = "sveta@gmail.com"
print(person)
person["email"] = "sveta123@gmail.com"
print(person)

del person["city"]
print(person)

print("email" in person)
print("city" in person)

dict_any_type = {1: "Sveta", "two": 2, (0, 1): "Sveta"}
print(dict_any_type)
print("====================")
dict_any_type[(True, False)] = True
print(dict_any_type)
print("====================")
dict_any_type[(False, True)] = True
print(dict_any_type)

prices = {"apple": 100, "orange": 200, "banana": 300}

for product in prices:
    print("Product: ",product)

for product, price in prices.items():
    print(f"Product: {product}, Price: {price}$")

print(list(prices.keys()))
print(list(prices.values()))
print(list(prices.items()))
print(sum(prices.values()))

#==================set(множество)============
colors = {"red", "blue", "yellow", "green", "blue", "red"}
print(colors)

empty_dict = {}
print(type(empty_dict))
empty_set = set()
print(type(empty_set))

unique_scores = set(scores)
print(unique_scores)



