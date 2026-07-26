def min_pair_sum(num: int) -> int:
    # Находим минимальную сумму любой пары цифр в четырехзначном числе
    # Преобразуем число в строку и берем цифры
    digits = [int(d) for d in str(num)]

    # Находим минимальную сумму среди всех пар
    min_sum = min(digits[i] + digits[j] for i in range(len(digits)) for j in range(i + 1, len(digits)))

    return min_sum

if __name__ == "__main__":
    num = int(input())
    print(min_pair_sum(num))
