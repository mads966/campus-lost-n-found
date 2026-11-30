
#tkinter popup documentation: https://www.w3schools.com/python/python_tkinter.asp
import tkinter as tk

def login_popup():
  #Creat popup window
  popup = tk.TopLevel(root)
  popup.geometry("400x20")
  popup.title("Login Window")
  
  #Add login label
  loginLabel = tk.Label(popup, text="Login", font=("Times New Roman", 30))
  loginLabel.pack()
  
  #Add in field for user input
  usernameLabel = tk.Label(popup, text="Username", font = ("Times New Roman", 20"))
  usernameLabel.pack()
  usernameEntry = tk.Entry(popup)
  usernameEntry.pack()
  
  passwordLabel = tk.Label(popup, text= "Password", font = ("Times New Roman", 20"))
  passwordLabel.pack()
  passwordEntry = tk.Entry(popup)
  passwordEntry.pack()
               
  loginButton =  tk.Button(popup, tex="Login", command = getLoginInfo)
          

  #Add signUp button
  signUpLabel = tk.Label(popup, text = "Don't have an accunt?", font = ("Times New Roman", 15))
  signUpButton = tk.Button(popup, text="Sign up", comman = sign_up)
  signUpButton.pack()

#Retrieve user login info
def getLoginInfo():
            
  
def login():
  
