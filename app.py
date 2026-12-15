
from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>College FAQ HELPER</h1>
    <p>It works.</p>
    <a href="/register">Register</a><br><br>
    <a href="/login">Login</a>
    """

@app.route("/about")
def about():
    return """
    <h1>COLLEGE FAQ HELPER</h1>
    <p>Built by Induja.</p>
    """

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        return f"<h2>Welcome {username}! Registration successful.</h2>"

    return """
    <h1>Register</h1>

    <form method="POST">
        <input type="text" name="username" placeholder="Enter Username" required><br><br>

        <input type="email" name="email" placeholder="Enter Email" required><br><br>

        <input type="password" name="password" placeholder="Enter Password" required><br><br>

        <button type="submit">Register</button>
    </form>

    <p>Already have an account? <a href="/login">Login</a></p>
    """

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        return f"<h2>Welcome {username}!</h2><p>Login successful.</p>"

    return """
    <h1>Login</h1>

    <form method="POST">
        <input type="text" name="username" placeholder="Enter Username" required><br><br>

        <input type="password" name="password" placeholder="Enter Password" required><br><br>

        <button type="submit">Login</button>
    </form>

    <p>New user? <a href="/register">Register</a></p>
    """

if __name__ == "__main__":
    app.run(debug=True)
