from datetime import datetime
# Используем библиотеку datetime
def day_of_year(date_str):

    date_obj = datetime.strptime(date_str, "%Y-%m-%d")
    # Получаем день года
    return date_obj.timetuple().tm_yday

date_input = input("Введите дату в формате YYYY-MM-DD: ")
print(day_of_year(date_input))