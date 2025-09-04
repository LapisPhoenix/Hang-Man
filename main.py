from random import choice, randint
from os import getcwd
from pathlib import Path


class Hangman:
    def __init__(self) -> None:
        # Status
        self._running = False
        self._turns = 0

        # Word
        self._current_word = None
        self._bad_guesses = []
        self._word_buffer = []
        self._errors = 0

        # File System
        self._root = Path(getcwd())
        self._words = self._root / "words"
        self._easy_words = self._words / "easy.txt"
        self._medium_words = self._words / "medium.txt"
        self._hard_words = self._words / "hard.txt"

        files = [self._words, self._easy_words, self._medium_words, self._hard_words]
        missing: list[Path] = []
        for file in files:
            if not file.exists:
                missing.append(file)
        
        if not missing:
            return
        
        for missing_file in missing:
            print(f"Missing File {missing_file.name}, {missing_file}.")
        
        exit(1)

    def set_word(self, word: str) -> None:
        self._current_word = word
        self._word_buffer = ['_'] * len(word)

    def random_word(self, difficulty: int) -> None:
        if not 0 <= difficulty <= 3:
            raise ValueError("Difficulty must be a value between 0 and 3. Easy = 0, Medium = 1, Hard = 2, Random = 3.")
        
        if 0 <= difficulty <= 2:
            self.set_word(self._get_random_word(difficulty))
            return
        
        diff = randint(0, 2)
        self.set_word(self._get_random_word(diff))

    def mainloop(self) -> None:
        if self._running:
            return
        self._running: bool = True

        if self._current_word is None:
            print("You must first select/add a word!")
            return
        
        while self._running:
            if self._errors == 6:
                print(f"Game Over! You lost in {self._turns} turns! The word was \"{self._current_word}\".")
                self._reset()
                break

            if ''.join(self._word_buffer) == self._current_word:
                print(f"You won in {self._turns} turns, nice!")
                self._reset()
                break
            
            print(f"Bad Letters: {', '.join(sorted(self._bad_guesses))}.")
            print(" ".join(self._word_buffer))

            user_input: str = input("> ")

            if user_input in ("quit", "exit", "close"):
                self._reset()
                break
            elif len(user_input) != 1:
                input("Only 1 character at a time please!")
                print("\033[A\033[K\033[A\033[K\033[A\033[K\033[A\033[K", end="")
                self._turns += 1
                continue

            self._guess(user_input)
            print("\033[A\033[K\033[A\033[K\033[A\033[K", end="")
            self._turns += 1

    def _get_random_word(self, difficulty: int):
        if difficulty == 0:
            with open(self._easy_words, "r") as easy:
                return choice(easy.readlines()).strip()
        elif difficulty == 1:
            with open(self._medium_words, "r") as medium:
                return choice(medium.readlines()).strip()
        elif difficulty == 2:
            with open(self._hard_words, "r") as hard:
                return choice(hard.readlines()).strip()

    def _guess(self, letter: str) -> None:
        if letter not in self._current_word:
            self._errors += 1
            self._bad_guesses.append(letter)
            return

        for i, character in enumerate(self._current_word):
            if character == letter:
                self._word_buffer[i] = letter 

    def _reset(self) -> None:
        self._running = False
        self._current_word = None
        self._word_buffer = []
        self._errors = 0
        self._turns = 0


if __name__ == "__main__":
    hangman = Hangman()
    hangman.random_word(3)
    hangman.mainloop()
