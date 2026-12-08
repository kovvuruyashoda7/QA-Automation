
import openpyxl

# 1. Load Excel workbook
workbook = openpyxl.load_workbook("products_testdata.xlsx")

# 2. Select worksheet
sheet = workbook["Sheet1"]

# 3. Read all rows
for row in sheet.values:
    print(row)



# 4. Close workbook
workbook.close()
