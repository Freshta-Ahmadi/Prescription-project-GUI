
from docxtpl import DocxTemplate
import os


def print_prescription(name, id_, age, gender, date, bp, temp, pr, inj, tab, syr, *args):
    doc = DocxTemplate('prescription_template.docx')
    info = {
        "name": name,
        "id": id_,
        "age": age,
        "gender": gender,
        "date": date,
        "bp": bp,
        "tem": temp,
        "pr": pr,
        "injection": inj,
        "tablet": tab,
        "syrup": syr
    }
    doc.render(info)
    doc.save('prescription.docx')
    os.startfile('prescription.docx', 'print')
