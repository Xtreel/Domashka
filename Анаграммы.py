from typing import List
from collections import defaultdict
def groupAnagrams(strs: List[str]) -> List[List[str]]:

    # Создаем словарь для хранения групп анаграмм
    anagram_groups = defaultdict(list)

    for s in strs:
        # Сортируем строку
        # Все анаграммы дадут одинаковую отсортированную строку
        sorted_s = ''.join(sorted(s))
        anagram_groups[sorted_s].append(s)

    # Возвращаем значения словаря как список списков
    return list(anagram_groups.values())

if __name__ == "__main__":
    strs1 = ["eat", "tea", "tan", "ate", "nat", "bat"]
    result1 = groupAnagrams(strs1)

    print(f"Вход: {strs1}")
    print(f"Выход: {result1}")
