# data types
"""
yh very good
day 3 of the global code
"""

# strings
name = "confidence"
name2 = "Kofi"
print(type(name))
print(name)

# numeric(integers, decimal(float, double))
age = 1000
distance = 12.77
print(age, distance)
print (type(age), type(distance))
#username = "123" is  a str because of the "".

#list
names = ["confidence", "Tilly", "Kofi", "Solowyse"] #list of string
ages = [13, 34, 67, 11, 365,] # list of integers
name_age = ["Kofi", 90, "Abena", 12]
print(name)
print(ages)
print(name_age)
#tuples
names_tuples = ("confidence", "Tilly", "Kofi", "Solowyse")
print(names_tuples)
print(type(names_tuples))

#set
names_sets = {"confidence", "Tilly", "Kofi", "Kofi", "Solowyse"}
print(names_sets)
print(type(names_sets))
# to delete a duplicate

#dictionary
students_data = {
    # key : value
    "Confidence": 23,
    "kofi": 45,
    "Ama": 43,
}
print(students_data)
# RULES FOR NAMING A VARIABLE
"""
1. don't start a variable with a number
2. avoid space in the variable 
3. use unserscores _ .
4.camel naming 'fullName'
5.Pascal naming 'FullName'

"""
# operations
 #sting Operations
first_name = "Global"
last_name = "Code"
full_name = first_name +" "+ last_name #string concatenation
print(full_name)
message = "my name is " + full_name
message = f"my name is {full_name}. my 3rd day at glo....."
print(message)
print(f"Length -> {len(first_name)}")

# User input?
#name = input("What is your name?")
#type(name)
#age = input("What is your age?")
#type(age)
print("after", first_name[0:])
print("after", first_name[-1])

"""
(4 + 5) addition
(8 * 3) multiplication
(4 / 3)division
(4.0 / 3)
(3 + 5 * 9)
** power
"""
a = 100
b = 43
c = 6
d = 87
print(a + b)
print(d*6)
a, b, c, d = 100, 43, 6, 87
print(a,b,c)
print(a+4)

#list operation
print(names)
names[0] = "Nyamedi"
print(students_data.get("kofi"))
print(students_data.items())
print(students_data.keys())
print(students_data.values())






