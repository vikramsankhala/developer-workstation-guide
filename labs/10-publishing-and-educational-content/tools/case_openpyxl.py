from openpyxl import Workbook
wb=Workbook(); s=wb.active; s.append(["Name","Score","Result"]); s.append(["Ravi",38,'=IF(B2>=40,"Pass","Resit")']); s.freeze_panes="A2"; wb.save("marks.xlsx")
print(s["C2"].value)
