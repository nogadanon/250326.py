# START

from docx import Document
from docx.shared import RGBColor
import difflib

# הקבצים שלך
file1 = "logo page Hebrew_Matholding.docx"
file2 = "logo page Hebrew_Matholding_1.docx"

# פונקציה לקרוא את הפסקאות + ה־Runs המקוריים
def get_runs(doc):
    """
    מחזיר רשימה של שורות, שכל שורה היא רשימה של Run
    """
    lines = []
    for para in doc.paragraphs:
        runs = []
        for run in para.runs:
            runs.append(run)
        lines.append(runs)
    return lines

doc1 = Document(file1)
doc2 = Document(file2)

runs1 = get_runs(doc1)
runs2 = get_runs(doc2)

# יצירת מסמך חדש
doc_new = Document()
doc_new.add_paragraph("שינויים בין הקבצים:\n")

# פונקציה להעתקת הפורמט של Run
def copy_run_format(new_run, old_run):
    font_new = new_run.font
    font_old = old_run.font

    font_new.name = font_old.name
    font_new.size = font_old.size
    font_new.bold = font_old.bold
    font_new.italic = font_old.italic
    font_new.underline = font_old.underline
    font_new.color.rgb = font_old.color.rgb
    font_new.all_caps = font_old.all_caps
    font_new.small_caps = font_old.small_caps
    font_new.shadow = font_old.shadow
    font_new.strike = font_old.strike

# פונקציה לסימון הבדלים במילים
def mark_diff_line(runs_line1, runs_line2):
    text1 = " ".join([r.text for r in runs_line1])
    text2 = " ".join([r.text for r in runs_line2])

    sm = difflib.SequenceMatcher(None, text1.split(), text2.split())
    p = doc_new.add_paragraph()

    words1 = text1.split()
    words2 = text2.split()

    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            for idx, w in enumerate(words1[i1:i2]):
                run = p.add_run(w + " ")
                # העתקת פורמט מ־Run המקורי
                old_run = runs_line1[i1 + idx] if i1 + idx < len(runs_line1) else runs_line1[-1]
                copy_run_format(run, old_run)
        elif tag == 'delete':
            for idx, w in enumerate(words1[i1:i2]):
                run = p.add_run(w + " ")
                old_run = runs_line1[i1 + idx] if i1 + idx < len(runs_line1) else runs_line1[-1]
                copy_run_format(run, old_run)
                run.font.strike = True
                run.font.color.rgb = RGBColor(255, 0, 0)
        elif tag == 'insert':
            for idx, w in enumerate(words2[j1:j2]):
                run = p.add_run(w + " ")
                old_run = runs_line2[j1 + idx] if j1 + idx < len(runs_line2) else runs_line2[-1]
                copy_run_format(run, old_run)
                run.font.bold = True
                run.font.color.rgb = RGBColor(0, 128, 0)
        elif tag == 'replace':
            # נמחק
            for idx, w in enumerate(words1[i1:i2]):
                run = p.add_run(w + " ")
                old_run = runs_line1[i1 + idx] if i1 + idx < len(runs_line1) else runs_line1[-1]
                copy_run_format(run, old_run)
                run.font.strike = True
                run.font.color.rgb = RGBColor(255, 0, 0)
            # נוסף
            for idx, w in enumerate(words2[j1:j2]):
                run = p.add_run(w + " ")
                old_run = runs_line2[j1 + idx] if j1 + idx < len(runs_line2) else runs_line2[-1]
                copy_run_format(run, old_run)
                run.font.bold = True
                run.font.color.rgb = RGBColor(0, 128, 0)

# השוואת השורות הקיימות
for i in range(min(len(runs1), len(runs2))):
    mark_diff_line(runs1[i], runs2[i])

# טיפול בשורות נוספות
for runs_line in runs1[len(runs2):]:
    p = doc_new.add_paragraph()
    for r in runs_line:
        run = p.add_run(r.text + " ")
        copy_run_format(run, r)
        run.font.strike = True
        run.font.color.rgb = RGBColor(255, 0, 0)

for runs_line in runs2[len(runs1):]:
    p = doc_new.add_paragraph()
    for r in runs_line:
        run = p.add_run(r.text + " ")
        copy_run_format(run, r)
        run.font.bold = True
        run.font.color.rgb = RGBColor(0, 128, 0)

# שמירת הקובץ
doc_new.save("differences_word_full_format.docx")
print("✅ קובץ differences_word_full_format.docx נוצר עם שמירת כל הפורמט המקורי")


# STOP
