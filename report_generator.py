import pandas as pd
from fpdf import FPDF
import math

# Load data
data = pd.read_csv("sales_data.csv")

# Analysis
total_products = len(data)
total_quantity = data["Quantity"].sum()
total_revenue = (data["Quantity"] * data["Unit Price"]).sum()
average_price = data["Unit Price"].mean()

class PDF(FPDF):
    def header(self):
        self.set_font("Arial", "B", 14)
        self.cell(0, 10, "Automated Sales Report", ln=True, align="C")
        self.ln(3)

    def footer(self):
        self.set_y(-15)
        self.set_font("Arial", "I", 8)
        self.cell(0, 10, f"Page {self.page_no()}", align="C")

# Create PDF (Landscape for wide table)
pdf = PDF(orientation="L")
pdf.set_auto_page_break(auto=True, margin=15)
pdf.add_page()

# Summary section
pdf.set_font("Arial", size=11)
pdf.cell(0, 8, f"Total Products: {total_products}", ln=True)
pdf.cell(0, 8, f"Total Quantity Sold: {total_quantity}", ln=True)
pdf.cell(0, 8, f"Total Revenue: Rs. {total_revenue:.2f}", ln=True)
pdf.cell(0, 8, f"Average Unit Price: Rs. {average_price:.2f}", ln=True)
pdf.ln(6)

# ---------- TABLE CONFIG ----------
page_width = pdf.w - 2 * pdf.l_margin
num_cols = len(data.columns)
col_width = page_width / num_cols
line_height = 6

# Function to calculate required row height
def get_row_height(row):
    max_lines = 1
    for item in row:
        text_width = pdf.get_string_width(str(item))
        lines = math.ceil(text_width / col_width)
        max_lines = max(max_lines, lines)
    return max_lines * line_height

# Table Header
pdf.set_font("Arial", "B", 8)
for col in data.columns:
    pdf.cell(col_width, line_height, col, border=1, align="C")
pdf.ln()

# Table Rows
pdf.set_font("Arial", size=8)

for _, row in data.iterrows():
    row_height = get_row_height(row)

    # Page break check
    if pdf.get_y() + row_height > pdf.page_break_trigger:
        pdf.add_page()
        pdf.set_font("Arial", "B", 8)
        for col in data.columns:
            pdf.cell(col_width, line_height, col, border=1, align="C")
        pdf.ln()
        pdf.set_font("Arial", size=8)

    x_start = pdf.get_x()
    y_start = pdf.get_y()

    for item in row:
        pdf.multi_cell(col_width, line_height, str(item), border=1)
        pdf.set_xy(x_start + col_width, y_start)
        x_start += col_width

    pdf.ln(row_height)

# Save PDF
pdf.output("Sales_Report.pdf")
print("PDF Report Generated Successfully!")
