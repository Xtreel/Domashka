def shift(s: str, shifts: list) -> str:

    # Сдвигаем каждую букву строки  на количество позиций,
    # s (str): исходная строка из строчных букв английского алфавита
    # shift (list): список чисел, указывающих сдвиг для каждой позиции

    # Вычисляем накопленные сдвиги с конца

    total_shift = 0
    result = []

    # Идем с конца строки, накапливая сумму сдвигов
    for i in range(len(s) - 1, -1, -1):
        # Добавляем текущий сдвиг к общему
        total_shift = (total_shift + shifts[i]) % 26

        # Получаем номер буквы (0-25)
        char_code = ord(s[i]) - ord('a')

        # Применяем накопленный сдвиг
        new_char_code = (char_code + total_shift) % 26

        # Преобразуем обратно в букву и добавляем в результат
        result.append(chr(new_char_code + ord('a')))

    # Разворачиваем результат, так как мы шли с конца
    return ''.join(reversed(result))

if __name__ == "__main__":
    # Тест 1
    s = "abc"
    shifts = [3, 5, 9]
    print(f"shift('{s}', {shifts}) = '{shift(s, shifts)}'")