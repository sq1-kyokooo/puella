#this is the axuliar class 
#to read anonymous data (like in live pdfs or excel files if not excel is provided in the settings)


import filetype
import pypdf

#errors for reading
from pypdf import errors
from config.settings import config
class Aux:
    ACCEPTABLE_FORMATS = [("xlsx","zip")]
    @staticmethod
    def read_settings()->bool | tuple:
        data = config()
        if data:
            return data
        else:
            return False
    @staticmethod
    def setup_setting_excel(path_files:tuple)->tuple:
        if not isinstance(Aux.read_settings(), bool):
            return path_files[0], path_files[-1]
        else:
            return Aux.read_settings()
    @staticmethod               #xlsx, pdf
    def validate_file_signature(path_files:tuple)->bool:
        fkind = filetype.guess(path_files[0])
        skind = filetype.guess(path_files[-1])
        if not fkind or not skind:
            return False   
        if (fkind.extension.lower() in Aux.ACCEPTABLE_FORMATS[0] and
            skind.extension.lower() in Aux.ACCEPTABLE_FORMATS[0]):
            return True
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
            print(str(empty))
            return False
        except errors.PdfReadError as read:
            print(str(read))
            return False
        except Exception as generic:
            print(str(generic))
            return False
        return False
