from openpyxl import Workbook, load_workbook
wb = Workbook(); ws = wb.active
ws.append(["Start",1000000]); ws.append(["Rate",0.075]); ws.append(["After 3y","=B1*(1+B2)^3"])
wb.save("reserve.xlsx"); print(load_workbook("reserve.xlsx").active["B3"].value)
