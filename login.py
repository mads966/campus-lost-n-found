
#tkinter popup documentation: https://www.w3schools.com/python/python_tkinter.asp
import tkinter as tk
from tkinter import messagebox

loginAttempts = 3
def login():
  #Creat popup window
  popup = tk.TopLevel(root)
  popup.geometry("400x200")
  popup.title("Login Window")
  
  #Add login label
  loginLabel = tk.Label(popup, text="Login", font=("Times New Roman", 30))
  loginLabel.pack()
  
  #Add in field for user input
  credentialsLabel = tk.Label(popup, text= "Enter Username and Password", front = ("Times New Roman", 25), padx=10, pady=30) )
  credentialsLabel.pack()
  
  usernameLabel = tk.Label(popup, text="Username", font=("Times New Roman", 20))
  usernameLabel.pack(pady = 5)
  usernameEntry = tk.Entry(popup)
  usernameEntry.pack(pady = 10)
  
  passwordLabel = tk.Label(popup, text= "Password", font = ("Times New Roman", 20))
  passwordLabel.pack(pady = 5)
  passwordEntry = tk.Entry(popup, show="*")
  passwordEntry.pack(pady = 10)
               
  loginButton =  tk.Button(popup, tex="Login", command = lambda:getLoginInfo(usernameEntry, passwordEntry))
  loginButton.pack(pady = 10)

  
  loginCounter = tk.Label(popup, text= "Attempts Left: "+str(loginAttempts), font=("Times New Roman", 15))
  loginCounter.pack()

  #Add signUp button
  signUpLabel = tk.Label(popup, text = "Don't have an accunt?", font = ("Times New Roman", 15),)
  signUpButton = tk.Button(popup, text="Sign up", command = sign_up)
  signUpButton.pack()

  popup.mainloop()
#Retrieve user login info
def getLoginInfo(usernameEntry, passwordEntry):
  global loginAttempts
  username = usernameEntry.get()
  password = passwordEntry.get()
  #Check if username and password are correct

  #if not correct
  
  if loginAttempts > 0:
    credentialsLabel.configure(text = "Incorrect username or password", fg = "red")  #Update credentials label
    usernameEntry.delete(0, tk.END)                                #Clear text box
    passwordEntry.delete(0, tk.END)
    loginAttempts-=1
    loginCounter.configure(text= "Attempts Left: "+str(loginAttempts))
  else:
    messagebox.showerror("Error", "You have run out of login attempts. Please try again after 10 minutes")
    popup.after(600000, popup.destroy)
    

def sign_up():
  popup.destroy()
  #call signup file
  
