from flask import Flask, render_template, request, make_response, redirect, url_for
import hashlib
import datetime
import base64
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

app = Flask(__name__)
app.secret_key = "crypto_failure_lab_secret_key"

# Initialize Argon2id password hasher for both labs
ph = PasswordHasher()

# Lab 1 user data with Argon2id hashes (generated from plaintext passwords)
LAB1_PASSWORDS = {
    "user1": "abc123",
    "admin": "admin",
    "user2": "qwerty",
}
LAB1_USERS = {user: ph.hash(pw) for user, pw in LAB1_PASSWORDS.items()}

# Lab 2 user data with Argon2id hashes (plaintext stored for verification)
LAB2_PASSWORDS = {
    "user1": "123",
    "admin": "admin",
    "user2": "qwerty",
}

def custom_hash(password):
    # Retained for compatibility; now returns Argon2id hash (not used for verification)
    return ph.hash(password)

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/lab1", methods=["GET", "POST"]) 
def lab1():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        if username in LAB1_USERS:
            try:
                if ph.verify(LAB1_USERS[username], password):
                    return render_template("lab1.html", user=username, success=True)
            except VerifyMismatchError:
                pass
        return render_template("lab1.html", success=False, failure=True)
    return render_template("lab1.html")


@app.route("/lab2", methods=["GET", "POST"]) 
def lab2():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        if username in LAB2_PASSWORDS:
            try:
                if ph.verify(LAB2_PASSWORDS[username], password):
                    return render_template("lab2.html", user=username, success=True)
            except VerifyMismatchError:
                pass
        return render_template("lab2.html", success=False, failure=True)
    return render_template("lab2.html")


@app.route("/lab3", methods=["GET", "POST"]) 
def lab3():
    if request.method == "GET":
        try:
            cookie = request.cookies.get("cookie")
            if cookie:
                decoded_cookie = base64.b64decode(cookie).decode()
                username, expire = decoded_cookie.split("|")
                expire = datetime.datetime.fromisoformat(expire)
                now = datetime.datetime.now()
                if now > expire:
                    return render_template("lab3.html", success=False, failure=False)
                elif username == "admin":
                    return render_template(
                        "lab3.html", success=True, failure=False, admin=True
                    )
                else:
                    return render_template(
                        "lab3.html", success=True, failure=False, admin=False
                    )
        except Exception as e:
            print(e)
            pass
        return render_template("lab3.html")

    elif request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        # In a real app, you'd validate credentials here
        if username == "User" and password == "P@$$w0rd":
            expire = datetime.datetime.now() + datetime.timedelta(minutes=60)
            cookie_data = f"{username}|{expire}"
            encoded_cookie = base64.b64encode(cookie_data.encode()).decode()
            response = make_response(
                render_template(
                    "lab3.html",
                    success=True,
                    failure=False,
                    admin=False,
                    logged_in=True,
                )
            )
            response.set_cookie("cookie", encoded_cookie)
            return response
        else:
            response = make_response(
                render_template("lab3.html", success=False, failure=True)
            )
            response.delete_cookie("cookie")
            return response

@app.route("/health")
def health_check():
    return "OK", 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
