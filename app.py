
from flask import Flask, render_template, render_template_string, request, redirect, url_for, session
import json
import os

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "temporary-development-key-change-before-deploy")
FILE = "books.json"

def load_books():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []

def save_books(books):
    with open(FILE, "w") as f:
        json.dump(books, f, indent=4)

HTML = """
<h1>Library Management System</h1>
{% if session.get('admin') %}
<p>Welcome, Admin! <a href="/admin/logout">Logout</a></p>
{% else %}
<p><a href="/admin/login">Admin Login</a></p>
{% endif %}
{% if session.get('admin') %}
<h2>Add New Book</h2>
<form action="/add" method="post">
    Book ID: <input name="id" required>
    Book Name: <input name="name" required>
    Author: <input name="author" required>
    <button>Add Book</button>
</form>
{% endif %}
<h2>Available Books</h2>
<table border="1" cellpadding="10">
<tr>
<th>ID</th>
<th>Name</th>
<th>Author</th>
<th>Status</th>
<th>Student Name</th>
<th>Action</th>
</tr>
{% for b in books %}
<tr>
<td>{{b.id}}</td>
<td>{{b.name}}</td>
<td>{{b.author}}</td>
<td>{{b.status}}</td>
<td>{{b.student if b.student else "-"}}</td>
<td>
{% if b.status == "Available" %}
<a href="/issue/{{b.id}}">Issue</a>
{% else %}
<a href="/return/{{b.id}}">Return</a>
{% endif %}
</td>
</tr>
{% endfor %}
</table>
"""

@app.route("/")
def home():
    return render_template_string(HTML, books=load_books())


@app.route("/add", methods=["POST"])
def add():
    if not session.get("admin"):
        return redirect(url_for("login"))

    books = load_books()
    books.append({
        "id": request.form["id"],
        "name": request.form["name"],
        "author": request.form["author"],
        "status": "Available"
    })
    save_books(books)
    return redirect(url_for("home"))



@app.route("/issue/<book_id>", methods=["GET", "POST"])
def issue(book_id):
    books = load_books()

    if request.method == "POST":
        student_name = request.form["student_name"]

        for b in books:
            if b["id"] == book_id and b["status"] == "Available":
                b["status"] = "Issued"
                b["student"] = student_name
                save_books(books)
                return redirect(url_for("home"))

        return redirect(url_for("home"))

    return render_template("issue.html", book_id=book_id)


@app.route("/return/<book_id>")
def return_book(book_id):
    books = load_books()
    for b in books:
        if b["id"] == book_id:
            b["status"] = "Available"
            b["student"] = ""
    save_books(books)
    return redirect(url_for("home"))


@app.route("/admin/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()

        admin_username = os.getenv("ADMIN_USERNAME", "admin").strip()
        admin_password = os.getenv("ADMIN_PASSWORD", "LibraryAdmin123!").strip()

        if username == admin_username and password == admin_password:
            session["admin"] = True
            return redirect(url_for("home"))

        return render_template_string("""
        <h2>Admin Login</h2>
        <p>Incorrect username or password!</p>
        <a href="/admin/login">Try Again</a>
        """)

    # Keep your existing GET login form here.


    return render_template_string("""
    <h2>Admin Login</h2>
    <form method="POST">
        Username: <input name="username" required><br><br>
        Password: <input type="password" name="password" required><br><br>
        <button type="submit">Login</button>
    </form>
    """)


@app.route("/admin/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)
