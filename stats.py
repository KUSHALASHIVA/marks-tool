import os


def average(marks):
    return round(sum(marks) / len(marks), 1)


def highest(marks):
    return max(marks)


def lowest(marks):
    return min(marks)


def pass_count(marks, pass_mark=None):
    if pass_mark is None:
        pass_mark = int(os.environ.get("PASS_MARK", 40))
    count = 0
    for mark in marks:
        if mark >= pass_mark:
            count += 1
    return count


def percentage(part, whole):
    if whole == 0:
        return 0.0
    return round(part / whole * 100, 1)

def failed_count(marks, pass_mark=40):
    return len(marks) - pass_count(marks, pass_mark)
