import tkinter as tk
from tkinter import messagebox

def sign_up():
 # Create popup window
  popup = tk.Toplevel(root)
  popup.geometry("400x500")
  popup.title("Sign Up Window")

  # Add sign up label
  signUpLabel = tk.Label(popup, text="Sign Up", font=("Times New Roman", 30))
  signUpLabel.pack()

  # Username label and entry
  usernameLabel = tk.Label(popup, text="Insert Username", font=("Times New Roman", 20))
  usernameLabel.pack(pady=5)
  usernameEntry = tk.Entry(popup)
  usernameEntry.pack(pady=5)

  # Password label and entry
  passwordLabel = tk.Label(popup, text="Insert Password", font=("Times New Roman", 20))
  passwordLabel.pack(pady=5)
  passwordEntry = tk.Entry(popup, show="*")
  passwordEntry.pack(pady=5)

  # Verify password label and entry
  verifyPasswordLabel = tk.Label(popup, text="Verify Password", font=("Times New Roman", 20))
  verifyPasswordLabel.pack(pady=5)
  verifyPasswordEntry = tk.Entry(popup, show="*")
  verifyPasswordEntry.pack(pady=5)

  # Email label and entry
  emailLabel = tk.Label(popup, text="Input Email", font=("Times New Roman", 20))
  emailLabel.pack(pady=5)
  emailEntry = tk.Entry(popup)
  emailEntry.pack(pady=5)



def get_sign_up_info():
  #Check is username matches on in the database

  #Check if password verification matches

  #Check if user inserted contact info

  #Check if contact info matches one in the database

  #Check 
