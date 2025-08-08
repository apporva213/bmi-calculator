from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/calculate', methods=['POST'])
def calculate():
    try:
        weight = float(request.form['weight'])
        h= float(request.form['height'])
        height = (h/100)
        bmi = weight / (height ** 2)
        category = ""

        # Determine BMI category
        if bmi < 18.5:
            category = "Underweight"
        elif 18.5 <= bmi < 24.9:
            category = "Normal weight"
        elif 25 <= bmi < 29.9:
            category = "Overweight"
        else:
            category = "Obese"

        return render_template('index.html', bmi=round(bmi, 2), category=category)
    except ValueError:
        return render_template('index.html', error="Invalid input! Please enter numeric values for weight and height.")


if __name__ == '__main__':
    app.run(debug=True)
