import csv
import os
from database.database import connect_database

REPORTS_DIR = "reports"
os.makedirs(REPORTS_DIR, exist_ok=True)

# Column order in the Payroll table (after adding "deductions"):
# payroll_id, employee_id, month, basic_salary, overtime_hours, overtime_pay, deductions, net_salary
HEADERS = ["Payroll ID", "Employee ID", "Month", "Basic Salary",
           "Overtime Hours", "Overtime Pay", "Deductions", "Net Salary"]


def _fetch_reports(month):
    connection = connect_database()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM Payroll WHERE month = ?", (month,))
    reports = cursor.fetchall()
    cursor.close()
    connection.close()
    return reports


def generate_monthly_reports():
    print("-" * 40)
    print("MONTHLY PAYROLL REPORT")
    print("-" * 40)

    month = input("Enter Month (YYYY-MM, e.g. 2026-07): ").strip()
    reports = _fetch_reports(month)

    if not reports:
        print("No payroll records found.")
    else:
        print("-" * 40)
        print("PAYROLL REPORT")
        print("-" * 40)

        for report in reports:
            print(f"Payroll ID      : {report[0]}")
            print(f"Employee ID     : {report[1]}")
            print(f"Month           : {report[2]}")
            print(f"Basic Salary    : {report[3]}")
            print(f"Overtime Hours  : {report[4]}")
            print(f"Overtime Pay    : {report[5]}")
            print(f"Deductions      : {report[6]}")
            print(f"Net Salary      : {report[7]}")
            print("-" * 40)


def export_reports():
    print("-" * 40)
    print("EXPORT PAYROLL REPORT")
    print("-" * 40)

    month = input("Enter Month (YYYY-MM, e.g. 2026-07): ").strip()
    reports = _fetch_reports(month)

    if not reports:
        print("No payroll records found.")
        return

    choice = input("Export as csv, pdf, or both? ").strip().lower()

    if choice in ("csv", "both"):
        csv_path = os.path.join(REPORTS_DIR, f"payroll_report_{month}.csv")
        with open(csv_path, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(HEADERS)
            writer.writerows(reports)
        print(f"CSV report saved as: {csv_path}")

    if choice in ("pdf", "both"):
        _export_pdf(month, reports)

    print("-" * 40)
    print("Payroll report exported successfully!")
    print("-" * 40)


def _export_pdf(month, reports):
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import A4
    from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
    from reportlab.lib.styles import getSampleStyleSheet

    pdf_path = os.path.join(REPORTS_DIR, f"payroll_report_{month}.pdf")
    doc = SimpleDocTemplate(pdf_path, pagesize=A4)
    styles = getSampleStyleSheet()

    elements = [Paragraph(f"Monthly Payroll Report - {month}", styles["Title"]), Spacer(1, 12)]
    table_data = [HEADERS] + [[str(v) for v in row] for row in reports]
    table = Table(table_data, repeatRows=1)
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2C3E50")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
    ]))
    elements.append(table)
    doc.build(elements)
    print(f"PDF report saved as: {pdf_path}")