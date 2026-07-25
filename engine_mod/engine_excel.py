# DEFINE ENGINE
from auxiliar_mod.aux import Aux
import pandas as pd
import itertools

# READS ALL THE HEADERS TABLE
global files
files= Aux.setup_setting_excel(Aux.read_settings())

class Engine_Excel:
    #path_save, excel_dir, pdf
    @staticmethod
    def get_sheets_from_file() -> list:
        # GETS DATA from file into RAM using ultra-fast calamine engine
        global excel_file 
        excel_file = pd.ExcelFile(path_or_buffer=files[1], engine='calamine')
       
        return excel_file.sheet_names

    @staticmethod
    def get_columns_per_sheets(listof: list[int | str]) -> list[dict]:
        sheet_table_columns: list[dict] = []
        for (_, name) in enumerate(listof):
            data_frame = pd.read_excel(io=excel_file, sheet_name=name, nrows=0)
            sheet_table_columns.append(
                {
                    name: data_frame.columns.to_list()
                }
            )
        return sheet_table_columns

    # base name to operate the generated file
    @staticmethod
    def set_base_name(listof: list[dict]) -> list[str]:
        first_column_table_name: dict = listof[0]
        base_name: list = next(iter(first_column_table_name.values()))
        not_unique = [] 
        for el in listof:
            if set(*el.values()) - set(base_name) == set():
                continue
            else:
                not_unique.append(list(set(*el.values()) - set(base_name)))

        base_name.extend(itertools.chain.from_iterable(not_unique))
            
        return base_name

    # Pre write-file
    @staticmethod
    def prewrite_file(columns) -> bool:
        try:
            with pd.ExcelWriter(path=files[0], engine='openpyxl', mode='w') as writer:
                df = pd.DataFrame(columns=columns)
                df.to_excel(excel_writer=writer, sheet_name="Sheet1", header=True, index=False)
            return True
        except Exception as ex:
            print("FAILED prewritefile(): ", str(ex))
            return False

    # prepares the data frame
    @staticmethod
    def prepare_dataframe(sheet_names: list[str], column_names: list[str]) -> pd.DataFrame:
        aggregate_dataframe = []
        for sheet in sheet_names:
            df = pd.read_excel(io=excel_file, sheet_name=sheet)
            df_aligned = df.reindex(columns=column_names)
            aggregate_dataframe.append(df_aligned)
            
        if aggregate_dataframe:
            master_dataframe = pd.concat(aggregate_dataframe, ignore_index=True)
        else:
            master_dataframe = pd.DataFrame(columns=column_names)
        return master_dataframe

    @staticmethod
    def write_into_prewritten_for_pdf(df: pd.DataFrame) -> bool:
        try:
            with pd.ExcelWriter(path=files[0], engine='openpyxl', mode='a', if_sheet_exists='new') as writer:
                df.to_excel(excel_writer=writer, sheet_name="Sheet1", header=True, index=False)
            return True
        except Exception as ex:
            print("FAILED write_into_prewritten(): ", str(ex))
            return False
    @staticmethod
    def write_into_prewritten(df: pd.DataFrame) -> bool:
        try:
            with pd.ExcelWriter(path=files[0], engine='openpyxl', mode='w') as writer:
                df.to_excel(excel_writer=writer, sheet_name="Sheet1", header=True, index=False)
            return True
        except Exception as ex:
            print("FAILED write_into_prewritten(): ", str(ex))
            return False