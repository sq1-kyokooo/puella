import json
def config()->list[str]:
    with open(file="config/settings.json", mode="r", encoding="utf-8") as file:
        data:dict = json.load(file)
        file.close()
    return list(data.values())
    
 