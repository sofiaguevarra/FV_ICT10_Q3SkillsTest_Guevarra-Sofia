from pyscript import display, document

def signup(event=None):
   fullname = document.getElementById("fullname").value
   username = document.getElementById("username").value
   password = document.getElementById("password").value
   has_letter = any(char.isalpha() for char in password) #We added the any since the isalpha() is strict; only letters will be accepted.
   #This is so that it will not be as strict as isalpha()
   has_num = any(char.isdigit() for char in password) #Same as isalpha(), but with numbers so it'll become isdigits()
   message = document.getElementById("message")

#we use the len() function in order for it to check if the username is greater than or equal to 7;
#  if the user entered their username and it is less than 7 characters long, 
   if len(username) <=7:
    message.innerText = "Username must contain at least 7 characters" #this display will appear.
    if password.isalpha():
        
        message.innerText = "Password must contain at least 1 letter" #This will appear if the user's pw doesn't contain a letter.
   elif len(password) <=10: #the len() functions the same as the username; only this time 10 is required.
       message.innerText = "Password must contain at least 10 characters"
   else:
       message.innerText = "Account created! 🎉" #When user meets the following conditions, this will appear.

#https://www.w3schools.com/python/python_conditions.asp
#https://www.w3schools.com/python/ref_func_len.asp
