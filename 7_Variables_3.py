#Assign values to variables
#Many Variables- Many values
x, y, z="apple", "orange", "bananna"#Note: No of variables must matches with no of values
print(x, y, z)
#Many variables - One value
x = y = z = 100
print(x, y, z)

#Unpacking
#If you have a collection of values in List, tuple etc, python allows you to extract values into variables. 
# This is called "Unpacking".
fruits=["apple", "mango", "cherry"]
print(fruits)
x, y, z = fruits
print(x, y, z)

#Output Variables
#Print function is used to output variables
#To Output variables, separate variables with ',' and also with '+'
#Note: In number data type, the '+' character works as a mathematical operator.
x = "Python"
y= "is easy"
z= "to learn"
print(x, y,z)
print(x + " " + y + " "+ z)#Adding space gives you the space between words

#For number data type
x, y, z = 100, 200, 300
print(x, y, z)
print(x + y + z)

# To combine string and number, use ','. '+' not allow you to combine string and number
# The best way to output multiple variables in the print() function is to separate them with commas, 
# which even support different data types.

print("My name is \"Manojna\". I am ", 29)
print("My name is Manojna. " + "I am 29")
#print("My name is Manojna " + "I am" + 29)#TypeError: can only concatenate str (not "int") to str

#Global Variables
#Variables that are created outside of a function are known as global variables.
#Global variables can be used by everyone, both inside of functions and outside.
#If you create a variable with the same name inside a function, this variable will be local, 
# and can only be used inside the function. 
# The global variable with the same name will remain as it was, global and with the original value.
#To create a global variable inside a function, you can use the global keyword.

#Example 1
x="awesome"

def myfunction():
    print("Python is " + x)
#function call
myfunction()

#Example 2
x="awesome"
def myfunction():
    x="fantastic"
    print("Python is " + x)#Inside function, local variable x value is printed
#function call
myfunction()
print("Python is " + x) #Outside of function, global variable x value is printed

#Example 3
def myfunction():
    global x
    x="fantastic"
    print("Python is " + x)
    #Inside function, global varible is defined using global keyword. #global x value is printed                    
#function call
myfunction()
print("Python is " + x) #Outside of function, global variable x value is printed

#Example 4
x="awesome"
def myfunction():
    global x
    x="fantastic"
    print("Python is " + x)
    #Inside function, global varible value is changed using global keyword. Updated global x value is printed.                   
#function call
myfunction()
print("Python is " + x) #Outside of function, global variable x value is printed