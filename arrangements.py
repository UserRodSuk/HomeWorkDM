from math import perm


def word_to_number(word, alphabet):
    free = list(alphabet)
    k = len(word)
    number = 0
    for i, letter in enumerate(word):
        index = free.index(letter)
        number += index * perm(len(free) - 1, k - i - 1)
        free.pop(index)
    return number + 1


def number_to_word(number, k, alphabet):
    free = list(alphabet)
    rest = number - 1
    word = ""
    for i in range(k):
        block = perm(len(free) - 1, k - i - 1)
        index, rest = divmod(rest, block)
        word += free.pop(index)
    return word


def check_alphabet(alphabet):
    if not alphabet:
        return "алфавит пуст."
    if any(c.isspace() for c in alphabet):
        return "в алфавите есть пробелы. Введите буквы подряд, например: abcd"
    repeated = sorted({c for c in alphabet if alphabet.count(c) > 1})
    if repeated:
        return "в алфавите повторяются символы: " + ", ".join(repeated)
    return None


def check_word(word, alphabet):
    if not word:
        return "слово пустое."
    unknown = sorted(set(word) - set(alphabet))
    if unknown:
        return f"этих символов нет в алфавите: {', '.join(map(repr, unknown))}"
    repeated = sorted({c for c in word if word.count(c) > 1})
    if repeated:
        return ("в размещении без повторений буквы не повторяются, "
                "а здесь повторяются: " + ", ".join(repeated))
    return None


def check_integer(text, low, high):
    if not text.isdecimal():
        return f"'{text}' не является натуральным числом."
    digits = text.lstrip("0") or "0"
    if len(digits) > len(str(high)) or not low <= int(digits) <= high:
        return f"число должно быть от {low} до {high}, а введено {text}."
    return None


def ask(prompt, check):
    while True:
        text = input(prompt).strip()
        error = check(text)
        if error is None:
            return text
        print("Ошибка:", error)


def main():
    print("Нумерация размещений без повторений")
    alphabet = ask("Введите алфавит (например, abcd): ", check_alphabet)
    n = len(alphabet)

    while True:
        print("\n1 - слово -> номер\n2 - номер -> слово\n0 - выход")
        choice = ask("Ваш выбор: ", lambda t: None if t in ("0", "1", "2")
                     else "введите 0, 1 или 2.")
        if choice == "0":
            break
        if choice == "1":
            word = ask("Размещение: ", lambda t: check_word(t, alphabet))
            print("Номер:", word_to_number(word, alphabet))
        else:
            k = int(ask(f"Длина размещения (1..{n}): ",
                        lambda t: check_integer(t, 1, n)))
            total = perm(n, k)
            number = int(ask(f"Номер (1..{total}): ",
                             lambda t: check_integer(t, 1, total)))
            print("Размещение:", number_to_word(number, k, alphabet))


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nВвод прерван, программа завершена.")
