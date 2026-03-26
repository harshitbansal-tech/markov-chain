import pandas as pd
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

def to_excel(dist, times, path):
    df1 = pd.DataFrame({"state": range(len(dist)), "qsd": dist})
    df2 = pd.DataFrame({"absorption_times": times})
    with pd.ExcelWriter(path) as writer:
        df1.to_excel(writer, sheet_name="QSD", index=False)
        df2.to_excel(writer, sheet_name="Absorption", index=False)

def to_pdf(metrics, path):
    doc = SimpleDocTemplate(path)
    styles = getSampleStyleSheet()
    content = [Paragraph(f"{k}: {v}", styles["Normal"]) for k,v in metrics.items()]
    doc.build(content)