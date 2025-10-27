import datetime

from typing import Any

from src.utils import function_by_return_hello, function_by_xlsx


def data_by_json_views(info_by_user_data: str) -> dict[str: Any]:
    """фукнция которая принимает дату и возвращает файл с данными об тразнакциях"""
    if info_by_user_data == "w":
        info_by_user_transaction = list(filter(lambda x: datetime.datetime.strptime(f"24.12.2021", "%d.%m.%Y") < datetime.datetime.strptime(x['Дата операции'], "%d.%m.%Y %H:%M:%S"), function_by_xlsx("../data/operations.xlsx")))
    elif info_by_user_data == "d":
        info_by_user_transaction = list(filter(lambda x: datetime.datetime.strptime(f"30.12.2021", "%d.%m.%Y") < datetime.datetime.strptime(x['Дата операции'], "%d.%m.%Y %H:%M:%S"), function_by_xlsx("../data/operations.xlsx")))
    elif info_by_user_data == "y":
        info_by_user_transaction = list(filter(lambda x: datetime.datetime.strptime(f"01.01.2021", "%d.%m.%Y") < datetime.datetime.strptime(x['Дата операции'], "%d.%m.%Y %H:%M:%S"), function_by_xlsx("../data/operations.xlsx")))
    elif info_by_user_data == "all":
        info_by_user_transaction = [i for i in info_by_user_data]
    else:
        info_by_user_transaction = list(filter(lambda x: datetime.datetime.strptime(f"01.12.2021", "%d.%m.%Y") < datetime.datetime.strptime(x['Дата операции'], "%d.%m.%Y %H:%M:%S"), function_by_xlsx("../data/operations.xlsx")))

    income = 0
    spending = 0
    #for i in info_by_user_transaction:
    #    if i['Сумма платежа'] > 0:
    #        income += i['Сумма платежа']
    #    else:
     #       spending += i['Сумма платежа']
    dict_income = {}
    dict_spending ={}
    for i in info_by_user_transaction:
        if i['Сумма платежа'] > 0:

            if i['Категория'] in dict_income:
                dict_income[i['Категория']] += i['Сумма операции']
            else:
                dict_income[i['Категория']] = i['Сумма операции']
        else:
            if i['Категория'] in dict_spending:
                dict_spending[i['Категория']] += i['Сумма операции']
            else:
                dict_spending[i['Категория']] = i['Сумма операции']
    a = dict(sorted(dict_spending.items(), key=lambda x: x[1]))
    new_dict = {"остальное": 0}
    for i in a:
         if list(a).index(i) < 5:
             new_dict[i] = a[i]
         else:
             new_dict["остальное"] += a[i]
    return new_dict
print(data_by_json_views("y"))