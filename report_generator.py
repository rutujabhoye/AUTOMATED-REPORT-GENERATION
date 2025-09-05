import pandas as pd
import matplotlib.pyplot as plt
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
import datetime

# ========== STEP 1: READ DATA ==========
data = pd.read_csv("data.csv")

# ========== STEP 2: ANALYZE DATA ==========
summary = {}
summary['Total Employees'] = len(data)
summary['Average Salary'] = round(data['Salary'].mean(), 2)
summary['Highest Salary'] = data['Salary'].max()
summary['Lowest Salary'] = data['Salary'].min()
summary['Department Count'] = data['Department'].nunique()

# Salary by Department
salary_by_dept = data.groupby('Department')['Salary'].mean().reset_index()

# ========== STEP 3: CREATE VISUAL CHART ==========
plt.figure(figsize=(6,4))
plt.bar(salary_by_dept['Department'], salary_by_dept['Salary'], color='skyblue')
plt.title('Average Salary by Department')
plt.xlabel('Department')
plt.ylabel('Average Salary')
plt.tight_layout()
plt.savefig("salary_chart.png")
plt.close()

# ========== STEP 4: BUILD PDF ==========
pdf_file = "Automated_Report.pdf"
doc = SimpleDocTemplate(pdf_file, pagesize=A4)
story = []
styles = getSampleStyleSheet()

# Cover Page
title = Paragraph("<para align=center><b><font size=18 color=blue>AUTOMATED DATA REPORT</font></b></para>", styles['Title'])
date_str = datetime.datetime.now().strftime("%d-%m-%Y")
date_para = Paragraph(f"<para align=center><font size=12>{date_str}</font></para>", styles['Normal'])
story.append(title)
story.append(Spacer(1, 20))
story.append(date_para)
story.append(Spacer(1, 40))

# Summary Section
story.append(Paragraph("<b>Summary of Data</b>", styles['Heading2']))
sum_table_data = [[k, v] for k, v in summary.items()]
sum_table = Table(sum_table_data, colWidths=[200, 200])
sum_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), colors.lightblue),
    ('TEXTCOLOR', (0,0), (-1,0), colors.black),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'),
    ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
    ('BOTTOMPADDING', (0,0), (-1,0), 12),
    ('GRID', (0,0), (-1,-1), 1, colors.black),
]))
story.append(sum_table)
story.append(Spacer(1, 20))

# Chart Section
story.append(Paragraph("<b>Visualization</b>", styles['Heading2']))
story.append(Image("salary_chart.png", width=400, height=300))
story.append(Spacer(1, 20))

# Detailed Data Section
story.append(Paragraph("<b>Employee Data</b>", styles['Heading2']))
table_data = [list(data.columns)] + data.values.tolist()
emp_table = Table(table_data, colWidths=[100,100,100,100])
emp_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), colors.grey),
    ('TEXTCOLOR', (0,0), (-1,0), colors.whitesmoke),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'),
    ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
    ('GRID', (0,0), (-1,-1), 0.5, colors.black)
]))
story.append(emp_table)

# Build PDF
doc.build(story)

print(f"PDF report generated: {pdf_file}")
