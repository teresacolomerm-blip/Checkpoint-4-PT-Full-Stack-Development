#Excercise 1
from decimal import Decimal

#List
my_list = ["tomate", "cebolla", "orégano"]
#Tuple
my_tuple = ("rojo", "blanco", "verde")
#Float
my_float = 4.56
#Integer
my_integer = 15
#Decimal
my_decimal = Decimal("5.76")
#Dictionary
my_dictionary = {
"name": "Teresa",
"age": "29",
"city": "Alicante",
}

print(my_list)
print(my_tuple)
print(my_float)
print(my_integer)
print(my_decimal)
print(my_dictionary)

#Excercise 2
import math

round_up_float = math.ceil(my_float)
print(round_up_float)

#Excercise 3
square_root = math.sqrt(my_float)
print(square_root)

#Excercise 4
first_element = list(my_dictionary.items())[0] 
print(first_element)

#Excercisse 5
second_element = my_tuple[1]
print(second_element)

#Excercise 6
my_list.append("cheese")
print(my_list)

#Excercise 7
my_list = ["tomate", "cebolla", "orégano"]
my_list[0] = "kiwi"
print(my_list)

#Excercise 8
my_list.sort()
print(my_list)

sorted_list = sorted(my_list)
print(sorted_list)

#Excercise 9
my_tuple += ("yellow",)
print(my_tuple)

