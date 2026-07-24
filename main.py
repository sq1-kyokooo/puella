from engine_mod.engine_excel import Engine_Excel as Engine

def main():
    sheets = Engine.get_sheets_from_file()
    columns = Engine.get_columns_per_sheets(listof=sheets)
    name = Engine.set_base_name(columns)
    if Engine.prewrite_file(name):
        print("File Pre-written!")
        print("Aggregating rows from all sheets...")    
        df = Engine.prepare_dataframe(sheet_names=sheets, column_names=name)
        if Engine.write_into_prewritten(df=df):
                print("Data added to the excel successfully!")
    return None

if __name__ == "__main__":
    main()