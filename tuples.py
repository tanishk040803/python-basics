#tuples are like lists ,but they cant be changed after they are created .they are unchangeable sequences 


# Empty tuple
empty = ()

# Tuple with items
point = (3, 5)
colors = ("red", "green", "blue") 

# Single item tuple needs comma!
single = (42,)  # Note the comma
not_tuple = (42)  # This is just 42 in parentheses

# Without parentheses (implicit)
coordinates = 10, 20

#accessing items 

print(point[0]) #3
print(colors[-1]) #blue

#slicing works too
print(colors[0:2]) # ("red" ,"green")

# Importanat tuple feature 
#	Initializing several variables together
#	Quickly reading data into separate variables

x,y =point
print(x,y)  # x=3 ,y=5

a,b,c = 1, 2 ,3


#swapping variables 

x,y=y,x
print(x,y)






