from trie import Trie


class ReverseTrieNode:
    """
    Вузол для додаткового зворотного Trie.

    Він потрібен для ефективного пошуку слів за суфіксом.
    Наприклад:
    apple -> elppa
    suffix "e" -> prefix "e" у зворотному Trie
    """

    def __init__(self):
        self.children = {}
        self.value = None
        self.count = 0


class Homework(Trie):
    """
    Клас Homework розширює базовий Trie двома методами:

    1. count_words_with_suffix(pattern)
       рахує кількість слів, які закінчуються на pattern.

    2. has_prefix(prefix)
       перевіряє, чи є хоча б одне слово з таким префіксом.
    """

    def __init__(self):
        super().__init__()
        self.reverse_root = ReverseTrieNode()
        self.inserted_words = set()

    def put(self, key, value=None):
        """
        Додає слово в основний Trie і додатково в reverse Trie.

        Основний Trie потрібен для has_prefix.
        Reverse Trie потрібен для count_words_with_suffix.
        """

        if not isinstance(key, str):
            raise TypeError(f"Illegal argument for put: key = {key} must be a string")

        super().put(key, value)

        if key not in self.inserted_words:
            self._put_reversed_word(key)
            self.inserted_words.add(key)

    def _put_reversed_word(self, word):
        """
    Додає перевернуте слово у reverse Trie.

    У кожному вузлі збільшуємо count.
    Це дозволяє швидко рахувати кількість слів із заданим суфіксом.
    """

        current = self.reverse_root
        current.count += 1

        for char in reversed(word):
            if char not in current.children:
                current.children[char] = ReverseTrieNode()

            current = current.children[char]
            current.count += 1

        current.value = True

    def count_words_with_suffix(self, pattern) -> int:
        """
            Повертає кількість слів, які закінчуються на заданий suffix.
            """

        if not isinstance(pattern, str):
            raise TypeError(
                f"Illegal argument for count_words_with_suffix: "
                f"pattern = {pattern} must be a string"
            )

        current = self.reverse_root

        for char in reversed(pattern):
            if char not in current.children:
                return 0

            current = current.children[char]

        return current.count

    def has_prefix(self, prefix) -> bool:
        """
        Повертає True, якщо існує хоча б одне слово із заданим префіксом.
        Повертає False, якщо такого префікса немає.
        """

        if not isinstance(prefix, str):
            raise TypeError(
                f"Illegal argument for has_prefix: "
                f"prefix = {prefix} must be a string"
            )

        current = self.root

        for char in prefix:
            if char not in current.children:
                return False

            current = current.children[char]

        return True

    def _count_words(self, node) -> int:
        """
        Рекурсивно рахує кількість завершених слів від поточного вузла.
        """

        count = 1 if node.value is not None else 0

        for child in node.children.values():
            count += self._count_words(child)

        return count

    def _has_words(self, node) -> bool:
        """
        Перевіряє, чи є хоча б одне завершене слово від поточного вузла.
        """

        if node.value is not None:
            return True

        for child in node.children.values():
            if self._has_words(child):
                return True

        return False


if __name__ == "__main__":
    trie = Homework()

    words = ["apple", "application", "banana", "cat"]

    for i, word in enumerate(words):
        trie.put(word, i)

    # Перевірка кількості слів, що закінчуються на заданий суфікс
    assert trie.count_words_with_suffix("e") == 1       # apple
    assert trie.count_words_with_suffix("ion") == 1     # application
    assert trie.count_words_with_suffix("a") == 1       # banana
    assert trie.count_words_with_suffix("at") == 1      # cat
    assert trie.count_words_with_suffix("xyz") == 0

    # Перевірка наявності префікса
    assert trie.has_prefix("app") is True               # apple, application
    assert trie.has_prefix("bat") is False
    assert trie.has_prefix("ban") is True               # banana
    assert trie.has_prefix("ca") is True                # cat

    # Перевірка регістру символів
    assert trie.has_prefix("App") is False
    assert trie.count_words_with_suffix("A") == 0

    # Перевірка некоректних даних
    try:
        trie.count_words_with_suffix(123)
    except TypeError:
        print("count_words_with_suffix коректно обробляє некоректні дані")

    try:
        trie.has_prefix(None)
    except TypeError:
        print("has_prefix коректно обробляє некоректні дані")

    print("Усі тести пройдено успішно.")

    print("-----------------------")
    print("\nРезультати перевірки суфіксів:")
    print("Слова, що закінчуються на 'e':", trie.count_words_with_suffix("e"))
    print("Слова, що закінчуються на 'ion':", trie.count_words_with_suffix("ion"))
    print("Слова, що закінчуються на 'a':", trie.count_words_with_suffix("a"))
    print("Слова, що закінчуються на 'at':", trie.count_words_with_suffix("at"))
    print("Слова, що закінчуються на 'xyz':", trie.count_words_with_suffix("xyz"))

    print("\nРезультати перевірки префіксів:")
    print("Чи є слова з префіксом 'app':", trie.has_prefix("app"))
    print("Чи є слова з префіксом 'bat':", trie.has_prefix("bat"))
    print("Чи є слова з префіксом 'ban':", trie.has_prefix("ban"))
    print("Чи є слова з префіксом 'ca':", trie.has_prefix("ca"))
    print("Чи є слова з префіксом 'App':", trie.has_prefix("App"))