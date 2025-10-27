import datetime
import json

import pandas

def function_by_return_hello() -> str:
    """фукнция которая возвращает приветствие в зависимости от времени"""

    time_new = datetime.datetime.now().hour
    if 5 < time_new < 12:
        return "Доброе утро"
    elif time_new < 18:
        return "Добрый день"
    elif time_new < 24:
        return "Добрый вечер"
    else:
        return "Доброй ночи"

def function_by_xlsx(link_by_xlsx_file: str) -> list[dict] | None:
    if not isinstance(link_by_xlsx_file, str):
        raise FileNotFoundError("неверный формат файла или файл отсутсвует")
    else:
        return pandas.read_excel(link_by_xlsx_file).to_dict(orient="records")

def function_by_json(user_list: list[dict]) -> str:
    """фукнция которая приобразует список словарей в json"""
    if type(user_list) != list:
        raise FileNotFoundError("неверный формат файла или файл отсутсвует")
    else:
        return json.dumps(user_list, ensure_ascii=False, indent=4)
