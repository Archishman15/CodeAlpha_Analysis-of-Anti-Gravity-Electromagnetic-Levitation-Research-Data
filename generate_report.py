from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        self.set_font("helvetica", "B", 15)
        self.cell(0, 10, "Anti-Gravity Technology Analysis Report", 0, 1, "C")
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font("helvetica", "I", 8)
        self.cell(0, 10, f"Page {self.page_no()}/{{nb}}", 0, 0, "C")

def create_report():
    pdf = PDF()
    pdf.add_page()
    pdf.set_font("helvetica", size=12)

    # Introduction
    pdf.set_font("helvetica", "B", 14)
    pdf.cell(0, 10, "1. Executive Summary", 0, 1)
    pdf.set_font("helvetica", size=12)
    intro = (
        "This report summarizes the findings from the recent analysis of Anti-Gravity "
        "and Electromagnetic Levitation research data. A synthetic dataset was analyzed "
        "comprising 1,000 experiments across three major labs. The analysis included data "
        "cleaning, exploratory data analysis, and rigorous hypothesis testing."
    )
    pdf.multi_cell(0, 10, intro)
    pdf.ln(5)

    # Key Findings
    pdf.set_font("helvetica", "B", 14)
    pdf.cell(0, 10, "2. Top 5 Key Findings", 0, 1)
    pdf.set_font("helvetica", size=12)
    findings = (
        "1. Material Superiority: Superconductors achieved significantly higher average "
        "levitation altitudes compared to Diamagnetic materials and EM Coils.\n"
        "2. Magnetic Flux Impact: There is a strong positive correlation between magnetic "
        "flux density and the achieved levitation altitude.\n"
        "3. Temperature Sensitivity: Higher temperature variances are heavily correlated with "
        "experiment failure. Thermal stability is critical.\n"
        "4. Power Inefficiency: Power consumption showed little to no correlation with "
        "increased levitation height, indicating current power is wasted as heat or noise.\n"
        "5. Lab Performance: Different lab locations showed distinct variations in success "
        "rates, suggesting environmental or methodological disparities."
    )
    pdf.multi_cell(0, 10, findings)
    pdf.ln(5)

    # Data Quality Issues
    pdf.set_font("helvetica", "B", 14)
    pdf.cell(0, 10, "3. Data Quality Issues Identified & Resolved", 0, 1)
    pdf.set_font("helvetica", size=12)
    issues = (
        "- Missing Values: Found in 'Power Consumption' and 'Magnetic Flux'. Resolved using median imputation.\n"
        "- Duplicates: 20 duplicated records were detected and removed.\n"
        "- Type Errors: Some timestamps were recorded as 'Unknown'. Converted to datetime with median imputation.\n"
        "- Outliers: Extreme anomalous gravity readings (e.g. 50+ N or <1 N) were detected and filtered out using the IQR method."
    )
    pdf.multi_cell(0, 10, issues)
    pdf.ln(5)

    # Recommendations
    pdf.set_font("helvetica", "B", 14)
    pdf.cell(0, 10, "4. Recommendations for Future Experiments", 0, 1)
    pdf.set_font("helvetica", size=12)
    recs = (
        "- Prioritize Superconductors for high-altitude levitation trials.\n"
        "- Implement stricter environmental controls to minimize temperature variance.\n"
        "- Audit power delivery systems since higher power isn't translating to higher levitation.\n"
        "- Standardize data logging practices across Lab Alpha, Beta, and Gamma to prevent missing values and 'Unknown' timestamps."
    )
    pdf.multi_cell(0, 10, recs)
    pdf.ln(5)

    # Surprising Patterns
    pdf.set_font("helvetica", "B", 14)
    pdf.cell(0, 10, "5. Surprising Patterns Discovered", 0, 1)
    pdf.set_font("helvetica", size=12)
    surprise = (
        "The lack of correlation between input power and levitation altitude was highly surprising. "
        "It was hypothesized that pushing more wattage into the EM coils or superconductors would linearly "
        "scale altitude. Instead, the data suggests a hard cap on efficiency, beyond which power is likely "
        "lost to thermal generation (which in turn increases temperature variance and failure probability)."
    )
    pdf.multi_cell(0, 10, surprise)

    # Save
    pdf.output("findings_report.pdf")
    print("PDF report 'findings_report.pdf' generated successfully.")

if __name__ == "__main__":
    create_report()
