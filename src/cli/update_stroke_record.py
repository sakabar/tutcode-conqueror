import sys
from src.stroke_manager import StrokeManager

def main():
    if len(sys.argv) != 2:
        print("Usage: python update_stroke_record.py <incorrect_kanjis>")
        sys.exit(1)

    db_path = 'data/strokes.txt'

    incorrect_kanjis = set(sys.argv[1])
    stroke_manager = StrokeManager()
    stroke_manager.load_from_file(db_path)

    input_text = sys.stdin.read()
    unique_kanji = set(list(input_text))

    rate_diffs = []
    for kanji in unique_kanji:
        is_correct = kanji not in incorrect_kanjis
        diff = stroke_manager.update_challenge(kanji, is_correct)
        if diff is not None:
            rate_diffs.append(diff)

    rate_diffs.sort()
    for old_rate, new_rate, kanji in rate_diffs:
        print(f"{kanji} {old_rate:.2%} -> {new_rate:.2%}")

    stroke_manager.save_to_file(db_path)

if __name__ == "__main__":
    main()
