"""Посчитать строки, слова и символы в UTF-8 файле."""

import argparse
import re
from collections import Counter
from pathlib import Path

WORD_PATTERN = re.compile(r"[^\W\d_]+(?:[-’'][^\W\d_]+)*")


def main() -> None:
    parser = argparse.ArgumentParser(description="Статистика текста")
    parser.add_argument("file", type=Path, help="текстовый файл в UTF-8")
    parser.add_argument("--top", type=int, default=5, help="сколько частых слов показывать")
    args = parser.parse_args()
    if args.top < 0:
        parser.error("--top должен быть не меньше нуля")

    try:
        text = args.file.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError) as exc:
        parser.exit(1, f"Не удалось прочитать файл: {exc}\n")

    words = WORD_PATTERN.findall(text.casefold())
    print(f"Строк: {len(text.splitlines())}")
    print(f"Слов: {len(words)}")
    print(f"Символов: {len(text)}")
    if words and args.top:
        print("Самые частые слова")
        for word, count in Counter(words).most_common(args.top):
            print(f"{word}: {count}")


if __name__ == "__main__":
    main()
