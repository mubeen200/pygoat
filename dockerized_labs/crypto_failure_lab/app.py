from flask import Flask, render_template, request, make_response, redirect, url_for
import hashlib
import datetime
import base64
from argon2 import PasswordHasher

# SHA-256 helper (replaces any SHA-1 usage)
def sha256_hash(data: str) -> str:
    """Return SHA-256 hex digest of the given string."""
    return hashlib.sha256(data.encode('utf-8')).hexdigest()

app = Flask(__name__)
app.secret_key = "crypto_failure_lab_secret_key"

# Lab 1 user data with Argon2id hashes (generated at import time)
ph = PasswordHasher()
LAB1_USERS = {
    "user1": ph.hash("abc123"),
    "admin": ph.hash("admin"),
    "user2": ph.hash("qwerty"),
}

# Lab 2 user data with Argon2id hashes (generated at import time)
LAB2_USERS = {
    "user1": ph.hash("123"),
    "admin": ph.hash("admin"),
    "user2": ph.hash("qwerty"),
}


def custom_hash(password):
    """Hash a password using Argon2id via PasswordHasher."""
    return ph.hash(password)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/lab1", methods=["GET", "POST"])
def lab1():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        stored_hash = LAB1_USERS.get(username)
        if stored_hash:
            try:
                if ph.verify(stored_hash, password):
                    return render_template("lab1.html", user=username, success=True)
            except Exception:
                pass
        return render_template("lab1.html", success=False, failure=True)
    return render_template("lab1.html")
@app.route("/lab2", methods=["GET", "POST"])
def lab2():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        stored_hash = LAB2_USERS.get(username)
        if stored_hash:
            try:
                if ph.verify(stored_hash, password):
                    return render_template("lab2.html", user=username, success=True)
            except Exception:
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
