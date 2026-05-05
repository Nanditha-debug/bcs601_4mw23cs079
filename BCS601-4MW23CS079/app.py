from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    active = request.args.get("tab", "add")
    result = ""

    if request.method == "POST":

        if active == "add":
            a = int(request.form["num1"])
            b = int(request.form["num2"])
            result = f"Sum = {a + b}"

        elif active == "evenodd":
            num = int(request.form["num"])
            result = "Even Number" if num % 2 == 0 else "Odd Number"

        elif active == "temp":
            c = float(request.form["celsius"])
            f = (c * 9/5) + 32
            result = f"Fahrenheit = {f}"

    return render_template("index.html", active=active, result=result)

if __name__ == "__main__":
    app.run(debug=True)