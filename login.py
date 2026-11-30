
#tkinter popup documentation: https://www.w3schools.com/python/python_tkinter.asp
from flask import Blueprint, render_template, request, session, redirect, url_for
import database
import time

login_bp = Blueprint("login", __name__)

MAX_ATTEMPTS = 3
LOCKOUT_TIME = 600  # 10 minutes


@login_bp.route("/login", methods=["GET", "POST"])
def login():

    # Check whether user is currently locked out
    lockout_until = session.get("lockout_until", 0)

    if time.time() < lockout_until:
        remaining_time = int(lockout_until - time.time())

        return render_template(
            "login.html",
            error_message="Too many failed attempts. Please try again later.",
            remaining_time=remaining_time
        )

    # Reset attempts after lockout expires
    if lockout_until:
        session.pop("lockout_until", None)
        session["login_attempts"] = 0

    if request.method == "POST":

        # Retrieve login information
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        # Check if username and password are correct
        if database.verify_user(username, password):

            # Reset login attempts
            session.pop("login_attempts", None)
            session.pop("lockout_until", None)

            # Store logged-in username
            session["username"] = username

            return redirect(url_for("home"))

        else:
            # Increase failed login attempts
            attempts = session.get("login_attempts", 0) + 1
            session["login_attempts"] = attempts

            attempts_left = MAX_ATTEMPTS - attempts

            if attempts >= MAX_ATTEMPTS:

                session["lockout_until"] = time.time() + LOCKOUT_TIME

                return render_template(
                    "login.html",
                    error_message="You have run out of login attempts. Please try again after 10 minutes.",
                    attempts_left=0
                )

            return render_template(
                "login.html",
                error_message="Incorrect username or password",
                attempts_left=attempts_left
            )

    return render_template(
        "login.html",
        attempts_left=MAX_ATTEMPTS
    )
