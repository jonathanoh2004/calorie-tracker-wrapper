from flask import Flask, render_template, request
from openai_handler import estimate_calories
from data_logger import log_meal, get_today_total

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    calories = None
    total_today = get_today_total()
    portion = ""
    meal = ""

    if request.method == "POST":
        meal = request.form["meal"]
        portion = request.form["portion"]
        full_description = f"{portion} of {meal}" if portion else meal

        calories = estimate_calories(full_description)

        if calories:
            log_meal(meal, calories, portion)

    return render_template("index.html", calories=calories, total_today=total_today, meal=meal, portion=portion)

if __name__ == "__main__":
    app.run(debug=True)
