import openpyxl


def get_excel_data1(file_path, sheet_name):
    # open the work book
    workbook = openpyxl.load_workbook(file_path)
    # fetch  the sheet name
    sheet = workbook[sheet_name]

    data = []
    for row in range(2, sheet.max_row+1 ):
        title = sheet.cell(row=row, column=1).value
        first_name= sheet.cell(row=row, column=2).value
        last_name = sheet.cell(row=row, column=3).value
        email = sheet.cell(row=row, column=4).value
        country_code= sheet.cell(row=row, column=5).value
        phone_number= sheet.cell(row=row, column=6).value
        nationality = sheet.cell(row=row, column=7).value
        day = sheet.cell(row=row, column=8).value
        month= sheet.cell(row=row, column=9).value
        year = sheet.cell(row=row, column=10).value
        passport_number = sheet.cell(row=row, column=11).value
        title1 = sheet.cell(row=row, column=12).value
        firstname = sheet.cell(row=row, column=13).value
        lastname= sheet.cell(row=row, column=14).value
        nationality1= sheet.cell(row=row, column=15).value
        date = sheet.cell(row=row, column=16).value
        month1= sheet.cell(row=row, column=17).value
        year1 = sheet.cell(row=row, column=18).value
        passportnumber = sheet.cell(row=row, column=19).value

        data.append((title,first_name,last_name,email,country_code,phone_number,nationality,day,month,year,passport_number
                     ,title1,firstname,lastname,nationality1,date,month1,year1,passportnumber))

    return data