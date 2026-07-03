from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route("/")
def login():
    return render_template("login.html")

@app.route("/auth", methods=["POST"])
def auth():

    username = request.form.get("username")
    password = request.form.get("password")

    if username == "admin" and password == "admin123":
        return redirect(url_for("dashboard"))

    return render_template(
        "login.html",
        error="Invalid Username or Password"
    )

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/predict", methods=["POST"])
def predict():

    salary = float(request.form.get("salary", 0))
    expense = float(request.form.get("expense", 0))
    savings = float(request.form.get("savings", 0))
    emi = float(request.form.get("emi", 0))
    credit = float(request.form.get("credit", 0))

    eligibility = (
        salary * 0.4 +
        savings * 0.3 +
        credit * 50 -
        expense * 0.2 -
        emi * 0.1
    ) / 1000

    intent = min(100, int((savings / max(salary,1))*100 + 60))

    if eligibility > 50:
        risk = "LOW"
        loan = "Home Loan"

    elif eligibility > 30:
        risk = "MEDIUM"
        loan = "Auto Loan"

    else:
        risk = "HIGH"
        loan = "Personal Loan"

    return render_template(
        "dashboard.html",
        eligibility=round(eligibility,2),
        intent=intent,
        risk=risk,
        loan=loan
    )

if __name__ == "__main__":
    app.run(debug=True)