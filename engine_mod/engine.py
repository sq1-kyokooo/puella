#DEFINE ENGINE
from config import settings
import pandas as pd
import itertools
#READS ALL THE HEADERS TABLE
global path_save
path_save,excel_dirs = settings.config()
class Engine:

    @staticmethod
    def get_sheets_from_file()->list:
        #GETS DATA from file 
        excel_file = pd.ExcelFile(path_or_buffer=excel_dirs[0])
        return excel_file.sheet_names

    @staticmethod
    def get_columns_per_sheets(listof: list[int | str])->list[dict]:
        sheet_table_columns:list[dict] = []
        for (_, name) in enumerate(listof):
            data_frame = pd.read_excel(io=excel_dirs[0], sheet_name=name)
            sheet_table_columns.append(
                {
                    name:data_frame.columns.to_list()
                }
            )
        return sheet_table_columns


    #base name to operate the generated file
    @staticmethod
    def set_base_name(listof:list[dict])->list[str]:
        first_column_table_name:dict = listof[0]
        base_name: list = next(iter(first_column_table_name.values()))
        not_unique = [] 
        for el in listof:
            if set(*el.values())-set(base_name)==set():
                continue
            else:
                not_unique.append(list(set(*el.values())-set(base_name)))

        base_name.extend(itertools.chain.from_iterable(not_unique))
            
        return base_name
    #Pre write-file
    @staticmethod
    def prewrite_file(columns)->bool:
        try:
            with pd.ExcelWriter(path=path_save,engine='openpyxl',mode='a',if_sheet_exists='replace') as writer:
                df = pd.DataFrame(columns=columns)
                df.to_excel(excel_writer=writer, sheet_name="Sheet1",header=True,startcol=-1,startrow=0)
                return True
        except Exception as ex:
            print("FAILED: ", str(ex))
            return False