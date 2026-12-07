import string


class Alphabet:
    def __init__(self, lang: str, letters: list[str] | str):
        self.lang = lang
        self.letters = list(letters)

    def print(self):
        print(f"Алфавіт ({self.lang}):", " ".join(self.letters))

    def letters_num(self) -> int:
        return len(self.letters)


class EngAlphabet(Alphabet):
    _letters_num = 26

    def __init__(self):
        super().__init__("En", string.ascii_uppercase)

    def s_en_letter(self, letter: str) -> bool:
        return letter.upper() in self.letters

    def letters_num(self) -> int:
        return self._letters_num

    @staticmethod
    def example() -> str:
        return "The quick brown fox jumps over the lazy dog."


if __name__ == "__main__":
    eng = EngAlphabet()
    eng.print()
    print("Кількість літер:", eng.letters_num())
    print("Чи є 'F' англійською літерою:", eng.s_en_letter("F"))
    print("Чи є 'Щ' англійською літерою:", eng.s_en_letter("Щ"))
    print("Приклад тексту:", EngAlphabet.example())