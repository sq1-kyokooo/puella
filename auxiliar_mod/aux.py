#this is the axuliar class 
#to read anonymous data (like in live pdfs or excel files if not excel is provided in the settings)


import filetype
import pypdf
from filetype.types import (archive, document)
#errors for reading
from pypdf import errors
from config.settings import config
class Aux:
    @staticmethod
    def read_settings()-> bool | list:
        data = config()
        if data:
            return data
        else:
            return False
    @staticmethod
    def setup_setting_excel(path_files:list)->list:
        if not isinstance(Aux.read_settings(), bool):
            return path_files
        else:
            return Aux.read_settings()
    @staticmethod               #xlsx[1], pdf[2]
    def validate_file_signature(list:list[str])->bool:
        print(list[1])
        print(list[2])
        fkind = filetype.guess(list[1])
        skind = filetype.guess(list[2])
        if not fkind or not skind:
            print("error in function validate_file_signature(): maybe format no valid?")
            return False 
        print("validating formats of files....")  
        if (isinstance(fkind, document.Xlsx))and(isinstance(skind, archive.Pdf)):
            return True
        print("error in function validate_file_signature(): maybe files not given?")
        return False

    @staticmethod #PDF only
    def validate_inner_pdf_data(path_file: str, password_file:str)->bool:
        try:
            reader = pypdf.PdfReader(stream=path_file)
            if reader.is_encrypted:
                #is encrypted cannot be accesible without a password provided
                try:
                    reader.decrypt(password=password_file)
                except errors.WrongPasswordError as read_decrypt:
                    print(str(read_decrypt))
                    return False
                except Exception as generic:
                    print(str(generic))
                    return False
            total_pages_found = reader.get_num_pages()
            if total_pages_found > 0:
                print(f"pdf successfully readed!, total pages found: {total_pages_found}")
                return  True
        except errors.EmptyFileError as empty:
            print(str(empty) + "error in validate_inner_pdf_data()")
            return False
        except errors.PdfReadError as read:
            print(str(read)  + "error in validate_inner_pdf_data()")
            return False
        except Exception as generic:
            print(str(generic) + "error in validate_inner_pdf_data()")
            return False
        print("Error in validate_inner_pdf_data(): While trying to read, maybe file path not given?")
        return False
