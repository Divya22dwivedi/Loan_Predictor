from flask import Flask, render_template, request
import pickle

app = Flask(__name__)

model = pickle.load(open("model/decision_tree_model.pkl", "rb"))

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/predict', methods=['POST'])
def predict():

    data = [
        int(request.form['no_of_dependents']),
        float(request.form['income_annum']),
        float(request.form['loan_amount']),
        float(request.form['loan_term']),
        int(request.form['cibil_score']),
        float(request.form['residential_assets_value']),
        float(request.form['commercial_assets_value']),
        float(request.form['luxury_assets_value']),
        float(request.form['bank_asset_value']),
        int(request.form['education']),
        int(request.form['self_employed'])
    ]

    prediction = model.predict([data])[0]

    if prediction == 1:
        result = "Loan Rejected ❌"
    else:
        result = "Loan Approved ✅"

    return render_template("index.html", prediction_text=result)

if __name__ == "__main__":
    app.run(debug=True)