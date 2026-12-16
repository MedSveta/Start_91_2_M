age = 17  # int
price = 18.65  # float
name = 'Sveta'  # str
is_name = True  # bool

fruits = ['apple', 'orange']  # list(список)
colors = ('red', 'blue')  # tuple(кортеж)
student = {"name": "Sveta", "age": 17, "price": 18.65}  # dict(словарь)
score = {2, 8, 5, 0, 3, 7, 3, 2}  # set(множество) уникальные значения
print(score)

print(type(score))
print(type(student))

# ===================String===================
str1 = 'Sveta'
str2 = "Sveta"
print(str1 + str2)
str3 = "My name is Sveta. \"Hello\""
print(str3)
str4 = "My name is Sveta. \nHello"
print(str4)

str5 = str1 + " " + str2
print(str5)

long_str = "Mama "*10
print(long_str)

city = "London"
temperature = 29.9
print(city, temperature)
print(f"Today in {city} temperature is {temperature} degrees celsius")
text1 = "My name is {} and I live in {}.".format(name, "Limassol")
print(text1)

word = "Privet"
print(word[0])
print(word[4])
print(word[2:5])
print(word[2:])
print(word[:4])
print(word[1:len(word)])
print(word[1:6])
print(word[-1])
print(word[-2])
print(word[::-1])

#==========================
text2 = " I like swimming. "
text3 = "i like swimming. "

print(text2.lower())
print(text2.upper())
print(text3.capitalize())
print(text3.title())

print(text2.strip())
print(text2.lstrip())
print(text2.rstrip())

print(text2.strip().replace("swimming.", "running."))

parts = text3.split(" ")
print(parts)
print(" ,".join(parts))

print("345267".isdigit())
print("DfrtE".isalpha())

#==================================
# 16.12.2026  --> "Year: 2026, month: 12, day: 16"

text5 = "16.12.2026"
text6 = text5.split(".")
print(f"Year: {text6[2]}, month: {text6[1]}, day: {text6[0]}")

date = '16.12.2026'
day, month, year = date.split('.')
print(f"Year: {year}, month: {month}, day: {date}")
#===============





