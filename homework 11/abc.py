import string


class Alphabet:
    def __init__(self, lang: str, letters: list[str]):
        self.lang = lang
        self.letters = letters

    def print_letters(self):
        print(f"Літери алфавіту ({self.lang}):", " ".join(self.letters))

    def letters_num(self) -> int:
        return len(self.letters)


class EngAlphabet(Alphabet):
    __letters_num = 26

    def __init__(self):
        super().__init__("En", list(string.ascii_uppercase))

    def letters_num(self) -> int:
        return self.__letters_num

    def is_en_letter(self, letter: str) -> bool:
        return letter.upper() in self.letters

    @staticmethod
    def example() -> str:
        return "The quick brown fox jumps over the lazy dog."


if __name__ == "__main__":
    eng = EngAlphabet()
    eng.print_letters()
    print("Кількість літер:", eng.letters_num())
    print("Чи є 'F' англійською літерою:", eng.is_en_letter("F"))
    print("Чи є 'Щ' англійською літерою:", eng.is_en_letter("Щ"))
    print("Приклад тексту:", EngAlphabet.example())