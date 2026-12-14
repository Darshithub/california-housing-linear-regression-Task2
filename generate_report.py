from pathlib import Path
import json
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, PageBreak

root = Path(__file__).resolve().parent
artifacts = root / 'artifacts'
rows = json.loads((artifacts / 'model_comparison.json').read_text(encoding='utf-8'))
best = rows[0]
pdf = root / 'Task2_Model_Comparison_Report.pdf'
doc = SimpleDocTemplate(str(pdf), pagesize=A4, rightMargin=16*mm, leftMargin=16*mm, topMargin=14*mm, bottomMargin=14*mm)
styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='TitleCenter', parent=styles['Title'], alignment=TA_CENTER, textColor=colors.HexColor('#0f172a'), fontSize=20, leading=24, spaceAfter=7))
styles.add(ParagraphStyle(name='SubCenter', parent=styles['Normal'], alignment=TA_CENTER, textColor=colors.HexColor('#475569'), fontSize=10, leading=13, spaceAfter=12))
styles.add(ParagraphStyle(name='BlueHead', parent=styles['Heading2'], textColor=colors.HexColor('#1d4ed8'), fontSize=13, leading=16, spaceBefore=6, spaceAfter=5))
styles.add(ParagraphStyle(name='Small', parent=styles['BodyText'], fontSize=8.2, leading=10, textColor=colors.HexColor('#334155')))

def picture(name, width=175*mm):
    p = artifacts / name
    return Image(str(p), width=width, height=width*0.37)

story = [Paragraph('Feature Engineering & Model Comparison', styles['TitleCenter']), Paragraph('Maincrafts Internship - Artificial Intelligence & Machine Learning Task 2', styles['SubCenter'])]
story += [Paragraph('Objective and methodology', styles['BlueHead']), Paragraph('This project extends the California Housing baseline by applying proper feature scaling, training three regression algorithms, and selecting the best model using objective test-set metrics. The dataset contains 20,640 observations and eight numeric features. The target is MedHouseVal, measured in $100,000 units.', styles['BodyText']), Spacer(1, 6)]
story += [Paragraph('<b>Models:</b> Linear Regression, Ridge Regression (alpha=1.0), and Decision Tree Regressor (max_depth=5). The data uses an 80/20 train-test split with random_state=42. StandardScaler is fitted within the Linear and Ridge pipelines using training data only, preventing data leakage.', styles['BodyText']), Spacer(1, 8)]

data = [[Paragraph('<b>Model</b>', styles['Small']), Paragraph('<b>MAE</b>', styles['Small']), Paragraph('<b>RMSE</b>', styles['Small']), Paragraph('<b>R2</b>', styles['Small'])]]
for row in rows:
    data.append([row['Model'], f"{row['MAE']:.4f}", f"{row['RMSE']:.4f}", f"{row['R2']:.4f}"])
table = Table(data, colWidths=[68*mm, 32*mm, 32*mm, 32*mm])
table.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#dbeafe')),('GRID',(0,0),(-1,-1),0.5,colors.HexColor('#cbd5e1')),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6)]))
story += [Paragraph('Performance comparison', styles['BlueHead']), table, Spacer(1, 7), Paragraph(f"<b>Selected model:</b> {best['Model']} because it achieved the lowest RMSE ({best['RMSE']:.4f}) and the highest R2 ({best['R2']:.4f}) among the tested models.", styles['BodyText']), Spacer(1, 8), picture('model_comparison.png'), Paragraph('Figure 1. RMSE and R2 comparison across the three regression models.', styles['Small']), PageBreak()]
story += [Paragraph('Visual validation and conclusion', styles['BlueHead']), picture('best_model_diagnostics.png'), Paragraph(f"Figure 2. Actual-vs-predicted and residual plots for the selected {best['Model']} model.", styles['Small']), Spacer(1, 8), Paragraph('The actual-vs-predicted plot shows how closely predictions follow the ideal diagonal relationship. The residual plot checks whether errors remain centered around zero and reveals any systematic pattern. The selected model is saved as a reusable joblib bundle together with its feature names and preprocessing pipeline.', styles['BodyText']), Spacer(1, 8), Paragraph('<b>Conclusion:</b> Comparing multiple algorithms provides a stronger decision than relying on one baseline model. The final selection is based on held-out test performance, and the notebook preserves the comparison table, plots, and reproducibility settings needed to audit the result.', styles['BodyText'])]

def footer(canvas, doc):
    canvas.saveState(); canvas.setFont('Helvetica', 8); canvas.setFillColor(colors.HexColor('#64748b')); canvas.drawString(16*mm, 8*mm, 'Maincrafts Internship - Task 2'); canvas.drawRightString(A4[0]-16*mm, 8*mm, f'Page {doc.page}'); canvas.restoreState()

doc.build(story, onFirstPage=footer, onLaterPages=footer)
print(pdf)
