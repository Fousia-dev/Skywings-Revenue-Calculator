from flask import Flask, render_template, request

app = Flask(__name__)

# Revenue rates per km
ECONOMY_RATE = 5
BUSINESS_RATE = 8
FIRST_RATE = 12


def calculate_revenue(economy, business, first, distance, aircraft):
    total_passengers = economy + business + first

    economy_revenue = economy * distance * ECONOMY_RATE
    business_revenue = business * distance * BUSINESS_RATE
    first_revenue = first * distance * FIRST_RATE

    base_revenue = economy_revenue + business_revenue + first_revenue

    surcharge = 0
    discount = 0
    bonus = 0

    # 10% surcharge if passengers > 300
    if total_passengers > 300:
        surcharge = 0.10 * base_revenue

    # 5% discount if distance > 5000
    if distance > 5000:
        discount = 0.05 * base_revenue

    # 100000 bonus if A380 and passengers > 250
    if aircraft == "A380" and total_passengers > 250:
        bonus = 100000

    total_revenue = base_revenue + surcharge - discount + bonus

    return base_revenue, surcharge, discount, bonus, total_revenue


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/calculate", methods=["POST"])
def calculate():
    economy = int(request.form["economy"])
    business = int(request.form["business"])
    first = int(request.form["first"])
    distance = int(request.form["distance"])
    aircraft = request.form["aircraft"]

    base, surcharge, discount, bonus, total = calculate_revenue(
        economy, business, first, distance, aircraft
    )

    return render_template("result.html",
                           base=base,
                           surcharge=surcharge,
                           discount=discount,
                           bonus=bonus,
                           total=total)


if __name__ == "__main__":
    app.run(debug=True)
