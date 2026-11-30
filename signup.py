import tkinter as tk
from tkinter import messagebox

def sign_up():
  popup = tk.TopLevel(root)
  popup.geometry("400x200")
  popup.title("Sign up Window")

  signUpLabel = tk.Label(popup, text="Sign Up", font=("Times New Roman", 30))
  signUpLabel.pack()



def get_sign_up_info():
  #Check is username matches on in the database

  #Check if password verification matches

  #Check if user inserted contact info

  #Check if contact info matches one in the database

  #Check 
