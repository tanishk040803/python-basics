#sets are collection that only store unique values . they automatically remove duplicates .
#we use curly braces but only when the set is not empty otherwise it will take it as a dictionary.

empty_set=set() #this is how we write a set .


numbers = {1, 2, 3, 4, 5} #this is also a set 

print(type(numbers))   # <class 'set'>
print(numbers)         # {1, 2, 3, 4, 5}

# Add element
numbers.add(6)
print(numbers)         # {1, 2, 3, 4, 5, 6}

# Remove element
numbers.remove(3)
print(numbers)         # {1, 2, 4, 5, 6}

# Check membership
print(2 in numbers)    # True

# Duplicate check
numbers.add(2)
print(numbers)         # {1, 2, 4, 5, 6} (no duplicate added)


# From a list (removes duplicates)
scores = [85, 90, 85, 92, 90]
unique_scores = set(scores)  # {85, 90, 92}

#basic operations 

colors = {"red", "blue"}

# Add items
colors.add("green")
print(colors)  # {'red', 'blue', 'green'}

# Remove items
colors.remove("blue")    # Error if not found
colors.discard("yellow") # No error if not found

# Check membership
if "red" in colors:
    print("Red is available")


#if list type is string then 

names =["alice","david","natalie","taylor","david"]
unique_names=list(set(names)) #this will remove the duplicates

print(unique_names)
