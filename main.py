import os

SENTENCE = (
    "Whisk an egg yolk with Kewpie mayo and hot noodle water into a glossy "
    "sauce, then toss in the noodles until every strand is silky, rich, "
    "and ramen-shop luxurious."
)


def main():
    assert 1 <= len(SENTENCE) <= 180
    assert SENTENCE.endswith(".") and SENTENCE.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
