# TASK-2: Automated Report Generation using Python

## 📌 Internship Task – CODTECH
This project is part of the Python Internship program under **CODTECH**, focusing on automated report generation.

---

## 📝 Task Description
Develop a Python script that:
- Reads data from a file
- Analyzes the data
- Automatically generates a well-formatted PDF report

The report must be generated using Python libraries such as **FPDF** or **ReportLab**.

---

## 🎯 Objective
The objective of this task is to demonstrate:
- File handling in Python
- Data analysis using Pandas
- Automated PDF report generation
- Handling large datasets with both horizontal and vertical scalability

---

## 🛠️ Technologies Used
- **Python 3.13**
- **Pandas** – for data analysis
- **FPDF (classic)** – for PDF generation

---

## 📂 Project Structure

---

## 📊 Dataset Description
The dataset (`sales_data.csv`) contains multi-dimensional sales information such as:
- Product details
- Category and brand
- Quantity sold
- Unit price
- Discounts and tax
- Region, month, and salesperson

The dataset is intentionally wide (many columns) and long (many rows) to test:
- Horizontal table fitting
- Vertical pagination in the PDF report

---

## ⚙️ Features Implemented
- Reads structured data from a CSV file
- Performs statistical analysis:
    - Total products
    - Total quantity sold
    - Total revenue
    - Average unit price
- Generates a **landscape-oriented PDF**
- Automatically adjusts column widths to fit the page
- Wraps text inside table cells
- Maintains borders for all columns
- Supports multi-page tables with headers repeated
- Adds page numbers to the footer

---

## ▶️ How to Run the Project

### 1️⃣ Install required libraries
```bash
pip install pandas fpdf
