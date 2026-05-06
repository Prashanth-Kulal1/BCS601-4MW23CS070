from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    result = ""

    if request.method == "POST":

        marks = int(request.form["marks"])

        if marks >= 85:
            result = "Distinction"
        elif marks >= 60:
            result = "First Class"
        elif marks >= 35:
            result = "Pass"
        else:
            result = "Fail"

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run()