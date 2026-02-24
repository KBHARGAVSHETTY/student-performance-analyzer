from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/submit", methods=["POST"])
def submit():
    name = request.form["name"]
    math = int(request.form["math"])
    programming = int(request.form["programming"])
    communication = int(request.form["communication"])

    average = (math + programming + communication) / 3
    if average>= 75:
       category = "Excellent" 
    elif average >=50:
        category = "Average"
    else:
        category = "Poor"



    return render_template(
        "result.html",
        name=name,
        average=average,
        category=category,
        
    )


if __name__ == "__main__":
    app.run(debug=True)