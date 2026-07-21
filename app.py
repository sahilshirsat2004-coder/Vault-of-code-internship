from flask import Flask, render_template, redirect, url_for

app = Flask(__name__)

books = [
    "Vistas",
    "Invention",
    "Rich & Poor",
    "Indian",
    "Macroeconomics",
    "Microeconomics"
]

borrowed = []

@app.route("/")
def home():
    return render_template("index.html", books=books)

@app.route("/borrow/<book>")
def borrow(book):
    if book in books:
        books.remove(book)
        borrowed.append(book)
    return redirect(url_for("home"))

@app.route("/return/<book>")
def return_book(book):
    if book in borrowed:
        borrowed.remove(book)
        books.append(book)
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)