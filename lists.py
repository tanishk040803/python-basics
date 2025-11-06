# In python , the lists are very dynamic we can store values of any types in it 

age=20
has_license=True

my_list = ["Tanishk" , age , has_license ,5.8]

print(my_list)

#indexing  - starts with 0

name= my_list[0]
print (name)

has_license=my_list[-4]

print (my_list[0:2])


#we can change lists in python

fruits= ["mango","banana","apple"]

print("Before any change :")
print(fruits )
print()  #this add the spacing between each list 



fruits[0]="Orange"
print("after changing mango with orange :")

print(fruits)
print()


fruits.append("kiwi")
#we can also insert using index
fruits.insert(1,"dragonfruit")
print("after doing append operation:")
print(fruits )


fruits.remove("banana") #1st option
print(fruits)

#we can also do it using indexing
del fruits[0]
last= fruits.pop()#this removes the last element


nums=[3,1,4,5,1,9]

print(len(nums)) #length =6
print(nums.count(1)) #count of 1 is : 2
print(nums.index(9)) # index of 9 is 5 as it starts from 0


nums.sort()
print(nums)

nums.reverse()
print(nums)

nums2 =nums.copy()

print(nums2)



cars = ["Macleren" ,"BMW" , "Mercedes"]

 
if "BMW" in cars:
    print("car is present!")
    if "mahindra" in cars:  
        print("car is there!")
    else:
      print("car not present")
       

  

    if cars:
        print("list has cars")
    else:
        print("list is empty")
