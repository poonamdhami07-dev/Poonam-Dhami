def calculatesquare(num):
    return num ** 2
num = int(input('Enter a number: '))
print(calculatesquare(num))


def calculatecube(a):
    return a ** 3
a = int(input('Enter a number: '))
print(calculatecube(a))


def greet_in_diff_language(language):
    greetings = {
        "english": "Hello",
        "spanish": "Hola",
        "french": "Bonjour",
        "german": "Hallo",
        "nepali": "Namaste",
        "hindi": "Namaste",
        "italian": "Ciao",
        "japanese": "Konnichiwa",
        "chinese": "Nǐ hǎo",
        "russian": "Privet",
        "korean": "Annyeonghaseyo",
        "arabic": "Marhaban",
        "pakistani": "Assalamu Alaikum",
    }

    return greetings.get(language.lower(), "Hello")

language = input("Enter a language: ")
print(greet_in_diff_language(language))


def average_of_three_numbers(a, b, c):
    print("The average of the three numbers is:", (a + b + c) / 3)
#dont take input first, complete the function first then take input
a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
c = int(input("Enter the third number: "))
average_of_three_numbers(a, b, c)


def name(first_name, last_name):
    print("Hello, " + first_name + " " + last_name + "!"+" Welcome to the program.")
first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")
name(first_name, last_name)

name(first_name, last_name)