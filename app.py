from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# In-memory data stores (can replace with SQLite later)
menu_items = []
bookings = []
visits = 5  # Hardcoded loyalty count for simplicity

@app.route("/")
def index():
    return render_template("index.html", menu=menu_items)

@app.route("/staff", methods=["GET", "POST"])
def staff():
    if request.method == "POST":
        name = request.form["name"]
        price = request.form["price"]
        calories = request.form["calories"]
        menu_items.append({"name": name, "price": price, "calories": calories})
        return redirect(url_for("staff"))
    return render_template("staff.html", menu=menu_items)

@app.route("/loyalty")
def loyalty():
    return render_template("loyalty.html", visits=visits)

@app.route("/report")
def report():
    # Fake stats for simplicity
    total_sales = len(bookings) * 10  # £10 per booking (dummy)
    return render_template("report.html", bookings=bookings, total_sales=total_sales)

@app.route("/book", methods=["POST"])
def book():
    name = request.form["name"]
    date = request.form["date"]
    people = request.form["people"]
    bookings.append({"name": name, "date": date, "people": people})
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
