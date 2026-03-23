import pandas as pd
from flask import Flask, request, jsonify, render_template
import re

app = Flask(__name__)

# Load CSV
data = pd.read_csv("Financial_Data.csv")

# Clean column names
data.columns = data.columns.str.strip()

print("CSV Columns:", data.columns)

# Get companies list
companies = data["Company"].unique().tolist()

# Get metrics list
metrics = list(data.columns)


# Detect companies in question
def detect_companies(question):

    found = []

    for c in companies:
        if c.lower() in question:
            found.append(c)

    return found


# Detect multiple years
def detect_years(question):

    years = re.findall(r"\b(20\d{2})\b", question)

    return [int(y) for y in years]


# Detect metric
def detect_metric(question):

    question = question.lower()

    for col in metrics:
        if col.lower() in question:
            return col

    if "revenue" in question:
        return "Total revenue"

    if "income" in question or "profit" in question:
        return "Net income"

    if "asset" in question:
        return "Total assets"

    if "liabilit" in question:
        return "Total liabilities"

    if "cash" in question:
        return "Net cash provided by operating activities"

    return None


def get_financial_answer(question):

    question = question.lower()

    companies_found = detect_companies(question)
    years = detect_years(question)
    metric = detect_metric(question)

    if metric is None:
        return "I couldn't understand the financial metric."

    if len(companies_found) == 0:
        return "Please mention a company like Microsoft, Tesla, or Apple."

    responses = []

    for company in companies_found:

        df_company = data[data["Company"] == company]

        # If multiple years asked
        if years:

            for y in years:

                df_year = df_company[df_company["Year"] == y]

                if df_year.empty:
                    responses.append(f"No data for {company} {y}")
                    continue

                value = df_year.iloc[0][metric]

                responses.append(f"{company} {y} {metric}: {value}")

        else:

            # If no year specified
            for _, row in df_company.iterrows():

                responses.append(f"{company} {row['Year']} {metric}: {row[metric]}")

    return "\n".join(responses)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    data_json = request.get_json()

    if not data_json:
        return jsonify({"reply": "No message received"})

    user_message = data_json.get("message", "")

    reply = get_financial_answer(user_message)

    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run(debug=True)