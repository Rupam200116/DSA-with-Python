"""Five beginner-friendly examples of Big O growth (Python 3)."""


def get_first_mark(marks):
    """O(1) time and O(1) auxiliary space for a nonempty list."""
    return marks[0]


def find_name(names, target):
    """O(log n) worst-case time and O(1) auxiliary space; names must be sorted."""
    left = 0
    right = len(names) - 1

    while left <= right:
        middle = (left + right) // 2

        if names[middle] == target:
            return middle
        elif names[middle] < target:
            left = middle + 1
        else:
            right = middle - 1

    return -1


def find_paper(papers, name):
    """O(n) worst-case time and O(1) auxiliary space."""
    for paper in papers:
        if paper == name:
            return True

    return False


def count_pairs(numbers):
    """O(n^2) time and O(1) auxiliary space; count all ordered pairs."""
    count = 0

    for first in numbers:
        for second in numbers:
            count += 1

    return count


def has_subset_sum(numbers, target, index=0):
    """O(2^n) worst-case time and O(n) auxiliary stack space."""
    if index == len(numbers):
        return target == 0

    include = has_subset_sum(
        numbers, target - numbers[index], index + 1
    )

    if include:
        return True

    return has_subset_sum(numbers, target, index + 1)


if __name__ == "__main__":
    marks = [88, 72, 95, 61, 77]
    print("O(1) - First mark:", get_first_mark(marks))

    names = ["Ayesha", "Diya", "Sneha", "Zara"]
    print("O(log n) - Found at index:", find_name(names, "Sneha"))

    papers = ["Anita", "Bharat", "Karan", "Diya", "Esha"]
    print("O(n) - Paper found:", find_paper(papers, "Karan"))

    print("O(n^2) - Total pairs:", count_pairs([10, 20, 30, 40]))

    numbers = [2, 4, 8]
    print("O(2^n) - Can form 7:", has_subset_sum(numbers, 7))
    print("O(2^n) - Can form 10:", has_subset_sum(numbers, 10))
