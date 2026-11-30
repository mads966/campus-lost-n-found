from flask import Flask, render_template, request
from tkinter import messagebox
import database
import re
import sqlite3
from login import login_bp

app = Flask(__name__)

app.register_blueprint(login_bp)
database.initialize_database()


@app.route("/")
def home():
    return render_template("login.html")


@app.route("/signup", methods=["GET", "POST"])
def signup():

    username_message = ""
    password_message = ""
    email_message = ""

    if request.method == "POST":

        # Retrieve information from HTML form
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        verifyPassword = request.form.get("verifyPassword", "")
        email = request.form.get("email", "").strip()

        # Check username
        if username == "":
            username_message = "Please insert a username"

        elif database.username_exists(username):
            username_message = "This username is taken"

        else:
            username_message = "Username accepted"

        # Check passwords
        if password == "" or verifyPassword == "":
            password_message = "Password is required"

        elif password != verifyPassword:
            password_message = "Password Does Not Match"

        else:
            password_message = "Passwords Match"

        # Check email
        if email == "":
            email_message = "Please insert an email address"

        elif database.email_exists(email):
            email_message = "There is already an account associated with this email"

        elif not re.match(r"^[\w.+-]+@[\w-]+\.[\w.-]+$", email):
            email_message = "Please insert a valid email address"

        else:
            email_message = "Valid Email"

        # Check whether all requirements are satisfied
        if (username_message == "Username accepted" and
            password_message == "Passwords Match" and
            email_message == "Valid Email"):

            try:
                database.create_user(username, password, email)

                return render_template(
                    "signup.html",
                    success_message="Account successfully created!"
                )

            except sqlite3.IntegrityError:
                username_message = "Username or email is already taken"

        return render_template(
            "signup.html",
            username_message=username_message,
            password_message=password_message,
            email_message=email_message
        )

    return render_template("signup.html")


if __name__ == "__main__":
    app.run(debug=True)
