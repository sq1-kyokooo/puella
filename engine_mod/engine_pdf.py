# this engine is the Responsible of manage pdf formats
# what this engine does is read pdf data and parses into excel format
# the main idea is connect this engine with excel engine in engine_excel.py
# all globals are module scope only
# TODO: Consider a possible way to cache data based on fixed size(MB)
import pdfplumber.pdf as pdf
from auxiliar_mod.aux import Aux
from engine_mod.engine_excel import excel_dirs
class Engine_Pdf:
    @staticmethod           #xlsx, pdf
    def set_global_pdf(path_files:tuple)->None:
        global pdfile
        pdfile = path_files[-1]
    #validate-instance for module
    @staticmethod
    def seek_and_validate()->None:
        if Aux.validate_file_signature(path_files=(excel_dirs, pdfile)) != True:
            print("Not a validate signature")
        if Aux.validate_inner_pdf_data(path_file=pdfile, password_file="None") != True:
            print("The pdf file is not readable")

    @staticmethod
    def extract_tables_from_pdf(buffer_or_path:str | bytes)->list[list]:
        
