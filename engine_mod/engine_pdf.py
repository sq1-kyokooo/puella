# this engine is the Responsible of manage pdf formats
# what this engine does is read pdf data and parses into excel format
# the main idea is connect this engine with excel engine in engine_excel.py
# all globals are module scope only
# TODO: Consider a possible way to cache data based on fixed size(MB)
import pdfplumber
from auxiliar_mod.aux import Aux
from pdfplumber.page import Page
import pandas
from engine_mod.engine_excel import Engine_Excel
#path_save, excel_dirs,pdf_file
file = Aux.setup_setting_excel(Aux.read_settings())



def extract_data(pagina: Page):
    config_bordes = {"vertical_strategy": "lines", "horizontal_strategy": "lines"}
    tabla = pagina.extract_table(table_settings=config_bordes)
    
    is_table_valid = (
        tabla is None or 
        len(tabla) <= 1 or 
        (len(tabla) > 0 and len(tabla[0]) <= 1)
    )
    
    if is_table_valid:
        print(" -> No classic table, changing to text mode")
        config_texto = {"vertical_strategy": "text", "horizontal_strategy": "text"}
        tabla = pagina.extract_table(table_settings=config_texto)
        
    return tabla
class Engine_Pdf:
    def __init__(self):
        pass
    #validate-instance for module
    @staticmethod
    def seek_and_validate()->bool:
        if Aux.validate_file_signature(list=file) is not True:
            print("Not a validate signature: error in function seek_and_validate() maybe path not loaded?")
            return False
        if Aux.validate_inner_pdf_data(path_file=file[2], password_file="None") is not True:
            print("The pdf file is not readable: error in function seek_and_validate() maybe path not loaded?")
            return False
        return True

    @staticmethod
    def transform_pdf_into_dataframes():
        print("entering in pdf...")
        dataframes_extraidos: list[pandas.DataFrame] = []
        with pdfplumber.open(path_or_fp=file[2]) as pdf:
            
            for page_num, page in enumerate(pdf.pages):
                tabla = extract_data(page)
                if tabla and len(tabla) > 1:
                    max_cols = max(len(r) for r in tabla)
                    
                    filas_encabezado = []
                    filas_de_tabla_reales = []
                    encontro_datos = False
                    
                    for fila in tabla:
                        celdas_llenas = [str(c).strip() for c in fila if c is not None and str(c).strip() != '']
                        
                        if len(celdas_llenas) == 0:
                            continue
                            
                        if len(celdas_llenas) < (max_cols - 1):
                            if not encontro_datos:
                                filas_encabezado.append(fila)
                            elif encontro_datos:
                                break
                            continue
                            
                        conteo_numeros = 0
                        for celda in celdas_llenas:
                            texto_limpio = celda.replace('(cid:3)', '-').replace(',', '').replace('%', '').strip()
                            try:
                                float(texto_limpio)
                                conteo_numeros += 1
                            except ValueError:
                                pass
                                
                        if (conteo_numeros / len(celdas_llenas)) >= 0.5:
                            encontro_datos = True
                            filas_de_tabla_reales.append(fila)
                        elif encontro_datos:
                            break
                        else:
                            filas_encabezado.append(fila)
                            
                    nombres_columnas = []
                    for col_idx in range(max_cols):
                        partes_titulo = []
                        for fila_enc in filas_encabezado:
                            if col_idx < len(fila_enc) and fila_enc[col_idx] is not None:
                                texto = str(fila_enc[col_idx]).replace('\n', ' ').strip()
                                if texto:
                                    partes_titulo.append(texto)
                        titulo_completo = " ".join(partes_titulo) if partes_titulo else f"Col_{col_idx}"
                        nombres_columnas.append(titulo_completo)
                        
                    datos_limpios = [
                        [str(celda).replace('(cid:3)', '-') if celda is not None else None for celda in fila]
                        for fila in filas_de_tabla_reales
                    ]
                    
                    df = pandas.DataFrame(data=datos_limpios, columns=nombres_columnas)
                    dataframes_extraidos.append(df)
                    
                    print(f" -> ¡Table found! {page_num + 1}!")
                    print(df.head())
                else:
                    print(f" -> Page. {page_num + 1}: Not valid table found.")
                    
        return dataframes_extraidos
    
    @staticmethod
    def write_into_excel(dataframes:list[pandas.DataFrame])->bool:
        for data in dataframes:
            if not Engine_Excel.write_into_prewritten(data):
                print("FAILED when trying writting data frame from pdf->excel, maybe path save isn't loaded?")
                return False
            else:
                continue
        print("Tables added successfully...")
        return True
