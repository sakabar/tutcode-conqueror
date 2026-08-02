class KanjiData:
    def __init__(self, kanji, stroke, challenge_count, correct_count, incorrect_count):
        self.kanji = kanji
        self.stroke = stroke
        self.challenge_count = challenge_count
        self.correct_count = correct_count
        self.incorrect_count = incorrect_count

        assert challenge_count == correct_count + incorrect_count

    @property
    def accuracy(self):
        return 0.0 if self.challenge_count == 0 else 1.0 * self.correct_count / self.challenge_count

class StrokeManager:
    def __init__(self):
        self.kanji_data = {}

    def load_from_file(self, file_path):
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                for line in f:
                    cols = line.strip().split()
                    kanji = cols[0]
                    _acc = cols[1]
                    stroke = cols[2]
                    challenge_count = int(cols[3])
                    correct_count = int(cols[4])
                    incorrect_count = int(cols[5])

                    kanji_data = KanjiData(kanji, stroke, challenge_count, correct_count, incorrect_count)

                    self.kanji_data[kanji] = kanji_data

        except FileNotFoundError:
            print(f"File not found: {file_path}")
        except Exception as e:
            print(f"An error occurred: {e}")

    def save_to_file(self, file_path):
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                kanji_keys = sorted(self.kanji_data.keys())

                for kanji in kanji_keys:
                    kanji_data = self.kanji_data[kanji]
                    msg = f"{kanji} {kanji_data.accuracy:.3f} {kanji_data.stroke} {kanji_data.challenge_count} {kanji_data.correct_count} {kanji_data.incorrect_count}"

                    f.write(msg + '\n')

        except Exception as e:
            print(f"An error occurred: {e}")

    def update_challenge(self, kanji, is_correct):
        if kanji not in self.kanji_data:
            return None

        kanji_entry = self.kanji_data[kanji]
        old_rate = kanji_entry.accuracy

        kanji_entry.challenge_count += 1
        if is_correct:
            kanji_entry.correct_count += 1
        else:
            kanji_entry.incorrect_count += 1

        new_rate = kanji_entry.accuracy
        return (old_rate, new_rate, kanji_entry.kanji)


    def get_poor_kanjis(self, cnt, min_challenge_count=0, acc_limit=None):
        arr = [ kanji for kanji in self.kanji_data.values() if kanji.challenge_count >= min_challenge_count ]

        if acc_limit is not None:
            arr = [ kanji for kanji in arr if kanji.accuracy <= acc_limit ]


        poor_kanjis = sorted(arr, key=lambda kanji: kanji.accuracy)[:cnt]
        return [poor_kanji.kanji for poor_kanji in poor_kanjis]
