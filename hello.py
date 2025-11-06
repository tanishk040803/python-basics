#Mainly we just create a virtual environment (venv) in the start and workspace before that .
# then we download pip requests using pip isntall commands and we get the library which can be used to download data and web page .
"""
first we create a folder then a folder inside it then open that folder in vs code then 
create a file to and save it as a workspace then we create a venv using appropirate command
then we install requests  using pip install requests. 
"""

import requests

# Download a web page
response = requests.get("https://api.github.com")
print(response.status_code)  # Should print 200



first_name= "tanishk"#string 
last_name = "katiyar" #string 
full_name = first_name + " " + last_name
user_age=22 #int
user_height =5.8 #float
is_student= True #boolean
print(f"my name is {full_name} and my age is {user_age} and my height is {user_height} ")


long_string=""" 
MY NAME IS TANISHK.
I AM LEARNING PYTHON JUST FOR THE AI ML FIELD 
 """

print(long_string)

long_dash = "-" * 40
print(long_dash)

len(long_string)

age=20

can_vote= age >=18

is_18 = age ==17

print(can_vote) #true
print(is_18) #false


#AND opration 
new_age = 25
has_license = True

# AND - both must be true
can_drive =new_age >= 16 and has_license
print(can_drive)  # True


# OR operation
day = "Saturday"
is_weekend = day == "Saturday" or day == "Sunday"
print(is_weekend)  # True

# NOT operation 
is_adult = age >= 18
is_child = not is_adult
print(is_child)  # False


agent_name = "Gojo"
print(agent_name.lower())
print(agent_name.upper())
print(agent_name.title())  # this capitalize all the first letter of words


temperature= 31
if temperature>30:
    print("Its vey hot!")
elif temperature>25:
    print("Its hot!")

else:
    print("Its nice weather")

new_age1=14
has_license=True

if new_age1>=16 and has_license:
    print("Can Drive")
else:
    print("Can't Drive")



