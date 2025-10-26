from flask import Flask, jsonify, request
import pandas as pd

app = Flask(__name__)

def analyze_transactions(file_path="sample_data.csv"):
    df = pd.read_csv(file_path)
    total_credit = df[df['Type'].str.upper() == 'CREDIT']['Amount'].sum()
    total_debit = df[df['Type'].str.upper() == 'DEBIT']['Amount'].sum()
    balance = total_credit - total_debit

    # Optional: category analysis
    top_spends = df[df['Type'].str.upper() == 'DEBIT']['Description'].value_counts().head(3)

    return {
        "total_credit": float(total_credit),
        "total_debit": float(total_debit),
        "balance": float(balance),
        "top_spending_categories": {k: int(v) for k, v in top_spends.to_dict().items()}
    }

@app.route('/')
def home():
    return jsonify({
        "message": "Welcome to Financial Summary API",
        "endpoints": ["/summary", "/upload"]
    })

@app.route('/summary', methods=['GET'])
def summary():
    result = analyze_transactions()
    return jsonify(result)

@app.route('/upload', methods=['POST'])
def upload():
    if 'file' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400
    file = request.files['file']
    df = pd.read_csv(file)
    df.to_csv("uploaded_data.csv", index=False)
    result = analyze_transactions("uploaded_data.csv")
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)
