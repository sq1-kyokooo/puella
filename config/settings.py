import json
def config():
    with open(file="config/settings.json", mode="r", encoding="utf-8") as file:
        data = json.load(file)
        file.close()
        return data["save"], data["excel_files"]
    
