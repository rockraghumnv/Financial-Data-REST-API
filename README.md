# 💰 Financial Summary API

A Flask-based REST API that reads financial transaction data and returns summarized insights — total credits, debits, balance, and top spending categories.

---

## 🚀 Features
- RESTful API endpoints built with Flask  
- Reads CSV data using Pandas  
- Returns financial summary in JSON format  
- Supports file upload for custom bank statements  

---

## 🧰 Tech Stack
- **Backend:** Flask (Python)
- **Data Processing:** Pandas
- **Format:** JSON REST API

---

## ⚙️ How to Run
```bash
pip install -r requirements.txt
python app.py
```

Then open:
```
http://127.0.0.1:5000/summary
```

---

## 📡 API Endpoints

| Method | Endpoint   | Description                     |
| ------ | ---------- | ------------------------------- |
| GET    | `/summary` | Returns summary from sample CSV |
| POST   | `/upload`  | Upload custom CSV for summary   |

---

## 🧩 Example Output

```json
{
  "total_credit": 85000,
  "total_debit": 9500,
  "balance": 75500,
  "top_spending_categories": {
    "Groceries": 1,
    "Electricity": 1,
    "Shopping": 1
  }
}
```

---

## 📌 Resume Line

**Financial Summary API (Flask, Pandas)** — Built a RESTful backend API that analyzes transaction data and returns JSON summaries of credits, debits, and spending categories, showcasing backend and data handling skills.

---

## 🏷️ Tags

`Flask` `Python` `REST API` `Fintech` `Data Analytics` `Pandas`
