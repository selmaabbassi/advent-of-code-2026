import math
def count_ids(ids: list[str]) -> dict[str, int]:
    dic: dict[str, int] = dict.fromkeys(ids, 0)
   
    for id in ids:
        dic[id] += 1

    return dic

def get_most_common_ids(ids: dict[str, int], number_of_common: int, reverseSorting: bool) -> list[int]:
    sorted_dic = dict(sorted(ids.items(), key=lambda item: item[1], reverse=reverseSorting))
    most_common_part_2 = []
    for i in range(number_of_common):
       key, value = sorted_dic.popitem()
       most_common_part_2.append(int(key))

    return most_common_part_2
      
      
def main():
    ids = []
    with open("tst.txt", "r", encoding="utf-8") as file:
       for line in file:
        ids.append(line.strip())

    counted = count_ids(ids)
    most_common = get_most_common_ids(counted, 3, False)
    most_common_part_2 = get_most_common_ids(counted, 3, True)
    answer = math.prod(most_common)
    answer_2 = math.prod(most_common_part_2)

    print(f"and the answer for part 1 is.... {answer} ⭐")
    print(f"and the answer for part 2 is.... {answer_2} ⭐⭐")


if __name__ == "__main__":
    main()