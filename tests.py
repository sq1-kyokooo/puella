from engine_mod.engine_pdf import Engine_Pdf





def tests():
    if Engine_Pdf.seek_and_validate() is not True:
        print("Failed to load pdf")
    list = Engine_Pdf.transform_pdf_into_dataframes()
    if not Engine_Pdf.write_into_excel(list):
        print("Failed while testing")
    else:
        print("Table correctly written!")
if __name__ == "__main__":
    tests()