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

  # Sign up button
  signUpButton = tk.Button(
    popup,
    text="Create Account",
    command=lambda: get_sign_up_info(
      usernameEntry,
      passwordEntry,
      verifyPasswordEntry,
      emailEntry,
      usernameLabel,
      verifyPasswordLabel,
      emailLabel
    )
  )
  signUpButton.pack(pady=10)

def get_sign_up_info(usernameEntry, passwordEntry, verifyPasswordEntry, emailEntry,
                     usernameLabel, verifyPasswordLabel, emailLabel):
  # Retrieve user input
  username = usernameEntry.get()
  password = passwordEntry.get()
  verifyPassword = verifyPasswordEntry.get()
  email = emailEntry.get()

  # Check if username already exists
  if username in usernames:
    usernameLabel.configure(text="This username is taken", fg="red")
  else:
    usernameLabel.configure(text="Username accepted", fg="green")

  # Check if passwords match
  if password != verifyPassword:
    verifyPasswordLabel.configure(text="Password Does Not Match", fg="red")
  else:
    verifyPasswordLabel.configure(text="Passwords Match", fg="green")

  # Check if email already exists
  if email in emails:
    emailLabel.configure(text="There is already an account associated with this email", fg="red")

  # Check if email is valid
  elif not re.match(r"^[\w.+-]+@[\w-]+\.[\w.-]+$", email):
    emailLabel.configure(text="Please insert a valid email address", fg="red")

  else:
    emailLabel.configure(text="Valid Email", fg="green")

