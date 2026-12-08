from flask import Flask, render_template, request, make_response, redirect, url_for
import hashlib
import datetime
import base64
from argon2.low_level import hash_secret, Type

app = Flask(__name__)
app.secret_key = "crypto_failure_lab_secret_key"

# Argon2id password hashing helper (using a static salt for deterministic demo purposes)
def argon2_hash(password: str) -> str:
    salt = b"static_salt_12345"
    return hash_secret(
        password.encode(),
        salt,
        time_cost=2,
        memory_cost=102400,
        parallelism=8,
        hash_len=32,
        type=Type.ID,
    ).decode()

# Lab 1 user data with Argon2id hashes (replaces insecure MD5 hashes)
LAB1_USERS = {
    "user1": argon2_hash("abc123"),
    "admin": argon2_hash("admin"),
    "user2": argon2_hash("qwerty"),
}

# Lab 2 user data with Argon2id hashes (replaces insecure SHA-256 hashes)
LAB2_USERS = {
    "user1": argon2_hash("123"),
    "admin": argon2_hash("admin"),
    "user2": argon2_hash("qwerty"),
}


def custom_hash(password):
    # Updated to use SHA-256 instead of insecure SHA-1
    return hashlib.sha256(password.encode()).hexdigest()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/lab1", methods=["GET", "POST"]) 
def lab1():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        # Use Argon2id for password hashing
        password_hash = argon2_hash(password)
        if username in LAB1_USERS and LAB1_USERS[username] == password_hash:
            return render_template("lab1.html", user=username, success=True)
        else:
            return render_template("lab1.html", success=False, failure=True)
    return render_template("lab1.html")


@app.route("/lab2", methods=["GET", "POST"]) 
def lab2():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        password_hash = custom_hash(password)
        if username in LAB2_USERS and LAB2_USERS[username] == password_hash:
            return render_template("lab2.html", user=username, success=True)
        else:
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
