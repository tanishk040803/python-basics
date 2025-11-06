person ={
   #these are stored in key value pairs. (name =key ,ishan = value)
    "name":"Ishan",
    "age": 22,
    "country":"India",
    "city": "Kanpur"

    }

person["name"] #tihs is how we can access the elements 

#we can also change the values

person["name"]="Tanishk"

# we can also add stuff to the dictionary

person["license"] = True

del person["license"] #we can also delete the values in dictionaries


#we can also create dictionaries like this 

scores = dict(math=95,english =36 ,hindi =42) #so subject are the keys here and the marks are the values
print(scores.get("math")) #another way to access the values , and we should use this


#ways to access the diffrent-diffrent things in the dictionaries
print(scores.keys())
print(scores.values())
print(scores.items())




#nested dictionaries 

students ={
    "Joshua":{"age":25 , "grade":"B"},
    "David":{"age":29 , "grade":"A"},
    "Anna":{"age":21 , "grade":"C"}
}

print(students["David"]["age"])