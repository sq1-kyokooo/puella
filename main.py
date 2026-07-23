from engine_mod.engine import Engine
def main():
    #arr = Engine.process_sheets(names=data, fp=relative_path)
    sheets = Engine.get_sheets_from_file()
    columns = Engine.get_columns_per_sheets(listof=sheets)
    name = Engine.set_base_name(columns)
    if Engine.prewrite_file(name):
        print("File Pre-written!")
    return None
if __name__ =="__main__":
    main()