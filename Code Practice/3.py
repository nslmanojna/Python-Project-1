#9.Create a Variable
#Store your name in a variable and print it.
name="Manojna"
print(name)

#Output:
#Manojna

#10. Create Multiple Variables
#Store city and age and print them.
city="Hyderabad"
age=29
print(city, age)
print(city)
print(age)
print(city,"\n",age)
#Print the two print staements in same line with end parameter
print(city, end ='')
print(age)
#Give space in end parameter so that two prints statements, prints with some space in between.
print(city, end =' ')
print(age)
#output:
#Hyderabad 29
#Hyderabad
#29
#Hyderabad 
 #29
#Hyderabad29
#Hyderabad 29

#11. Change Variable Value
#Assign a value to a variable and later change it.

x=100 #number value
print(x)
x=200
print(x)#X value changed from 100 to 200

#Output:
#100
#200

#12. Multiple Variables in One Line
#Assign values to three variables in one line.

x,y,z = "Apple", "Mango", "Guava"
print(x,y,z)

#output:
#Apple Mango Guava

#13. Same Value to Multiple Variables
#Assign the same value to three variables.
x = y = z = 100
print(x)
print(y)
print(z)

#Output:
#100
#100
#100

#14. Print Variable with Text
#Store a name and display: My name is Rahul

name="Rahul"
print("My name is " + name)
print("My name is", name)

#Output:
#My name is Rahul
#My name is Rahul

#15. Concatenate Strings
#Join first name and last name.
first_name="John"
last_name="Doe"

print(first_name + " " + last_name)

#Output:
#John Doe

