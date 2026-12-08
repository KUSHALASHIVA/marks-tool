"""Marks Tool - print a short report for a list of marks."""
from config import load_env
from stats import average, highest, lowest, pass_count, percentage

MARKS = [72, 65, 88, 91, 54]


def main():
    settings = load_env()
    pass_mark = int(settings.get("PASS_MARK", 40))
    passed = pass_count(MARKS, pass_mark)

    print(settings["APP_NAME"])
    print("Count  :", len(MARKS))
    print("Average:", average(MARKS))
    print("Highest:", highest(MARKS))
    print("Lowest :", lowest(MARKS))
    print("Passed :", passed, "of", len(MARKS))
    print("Percent:", percentage(passed, len(MARKS)), "%")


if __name__ == "__main__":
    main()
# End of Marks Tool report
