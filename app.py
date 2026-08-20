from flask import Flask, render_template, request
import pickle

app = Flask(__name__)

# Load trained model
model = pickle.load(open("cbc_model.pkl", "rb"))
label = pickle.load(open("label_encoder.pkl", "rb"))

# Home Page
@app.route('/')
def home():
    return render_template("home.html")

# About Page
@app.route('/about')
def about():
    return render_template("about.html")

# Prediction Page
@app.route('/predict', methods=['GET', 'POST'])
def predict():

    prediction = ""

    if request.method == 'POST':
        features = [
    float(request.form['wbc']),
    float(request.form['lymp']),
    float(request.form['neutp']),
    float(request.form['lymn']),
    float(request.form['neutn']),
    float(request.form['rbc']),
    float(request.form['hgb']),
    float(request.form['hct']),
    float(request.form['mcv']),
    float(request.form['mch']),
    float(request.form['mchc']),
    float(request.form['plt']),
    float(request.form['pdw']),
    float(request.form['pct'])
]

        result = model.predict([features])[0]

        prediction = label.inverse_transform([result])[0]

    return render_template("predict.html",
                           prediction=prediction)

if __name__ == "__main__":
    app.run(debug=True)