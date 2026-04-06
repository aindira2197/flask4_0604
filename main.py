from flask import Flask, render_template

app = Flask(__name__)

@app.route('/patients')
def patients_page():
    patients = [
        {"name": "Hamid",    "age": 65, "status": "Qabul kutmoqda"},
        {"name": "Sarvinoz", "age": 30, "status": "Qabul bo'ldi"},
        {"name": "Jasur",    "age": 45, "status": "Qabul kutmoqda"},
        {"name": "Dilnoza",  "age": 28, "status": "Qabul bo'ldi"},
    ]

    return render_template("patients.html", patients=patients)

if __name__ == '__main__':
    app.run(debug=True)
