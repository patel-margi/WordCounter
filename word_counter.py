from collections import Counter

try:
    file_name = input("Enter file name: ")

    with open(file_name, "r") as file:
        text = file.read()

    words = text.lower().split()

    total_words = len(words)
    total_characters = len(text)
    total_lines = text.count("\n") + 1

    word_frequency = Counter(words)

    most_common_word, count = word_frequency.most_common(1)[0]

    print("\n" + "=" * 40)
    print("        WORD COUNTER REPORT")
    print("=" * 40)

    print(f"Total Lines      : {total_lines}")
    print(f"Total Words      : {total_words}")
    print(f"Total Characters : {total_characters}")
    print(f"Most Common Word : '{most_common_word}' ({count} times)")

    print("\nTop 5 Most Frequent Words:")
    for word, freq in word_frequency.most_common(5):
        print(f"{word} : {freq}")

except FileNotFoundError:
    print("Error: File not found.")

except Exception as e:
    print("Something went wrong:", e)