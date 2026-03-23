# Financial Data Chatbot 

## Overview

This project presents an **AI-powered financial chatbot** developed using **Flask** and **Pandas**, designed to interpret natural language queries and provide accurate financial insights.
The chatbot enables users to retrieve key financial metrics—such as revenue, net income, assets, liabilities, and cash flow—for selected companies across multiple years. 

## Project

This project was developed as part of a **Mini Project for the GenAI Job Simulation issued by Forage and Boston Consulting Group (BCG)**.

As part of this simulation:
* A structured dataset was **prepared and refined** by analyzing financial records of:
  * Tesla
  * Apple
  * Microsoft
* The dataset spans the fiscal years:
  * 2021
  * 2022
  * 2023

## Tech Stack

* **Python**
* **Flask** – Backend framework for API development
* **Pandas** – Data manipulation and analysis
* **Regular Expressions (re)** – Pattern-based text extraction
* **HTML** – Frontend interface

### Data Retrieval and Response Generation

* Filters dataset based on extracted entities
* Handles:
  * Single or multiple companies
  * Single or multiple years
* Returns structured, human-readable responses


## API Endpoints

### **GET /**

* Renders the frontend interface (`index.html`)

### **POST /chat**

Handles user queries and returns chatbot responses.


#### Request:

```json
{
  "message": "What is Apple's revenue in 2022?"
}
```
#### Response:

```json
{
  "reply": "Apple 2022 Total revenue: XXXX"
}
```

## Sample Queries

* “What is Tesla’s revenue in 2021?”
* “Show Microsoft net income for 2022 and 2023”
* “What are Apple’s total assets?”
* “Compare Tesla and Apple revenue in 2023”
