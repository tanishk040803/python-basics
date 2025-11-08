#remove duplicates using a set

numbers=[1,2,2 ,3,4,3,5]
not_duplicate=set(numbers)

print(not_duplicate)

#checking if element is present or not
if 3 in numbers:
    print("it is present!")
else:
    print("not present!")

#find common element
nums1={1,2,3,4}
nums2={3,4,5,6}

common = nums1 & nums2
print(common)

#finding elements that are in nums1 but not in nums2 

diffrence = nums1 - nums2
print(diffrence) 

#finding all elements but not duplicates 

union= nums1 | nums2
print(union)

#finding length
print(len(union))


#Find elements that are in {1, 2, 3, 4} or {3, 4, 5, 6} but not in both.
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

result = a ^ b
print(result)


#Check if {1, 2} is a subset of {1, 2, 3, 4}.

small={1,2}
big={1,2,3,4}
print(small<=big) #true (<=) this checks if all the elements of small are in big 


#check if there are elements in common 
x= {1,2}
y= {3,4}

if x.isdisjoint(y): #disjoint checks that they dont have any common element.
    print("they have no elments in common!")
else:
    print("they share some elements.")

# printing the numbers that appeared only once 
nums = [1, 2, 2, 3, 4, 4, 5]

unique = set()
duplicates = set()

for num in nums:
    if num in unique:
        duplicates.add(num)
    else:
        unique.add(num)   

only_once = unique - duplicates
print(only_once)

#if we want duplicate we can just return the duplicate variable.




