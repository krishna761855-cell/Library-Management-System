
from flask import Flask, render_template, render_template_string, request, redirect, url_for
import json
import os

app = Flask(__name__)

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

<h2>Add New Book</h2>
<form action="/add" method="post">
    Book ID: <input name="id" required>
    Book Name: <input name="name" required>
    Author: <input name="author" required>
    <button>Add Book</button>
</form>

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

if __name__ == "__main__":
    app.run(debug=True)
