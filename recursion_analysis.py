"""Recursive directory analysis for the simulated ransomware incident."""
import os


def sum_list(numbers):
    if not numbers:
        return 0
    return numbers[0] + sum_list(numbers[1:])


def count_even(numbers):
    if not numbers:
        return 0
    return (numbers[0] % 2 == 0) + count_even(numbers[1:])


def find_strings_with(strings, target):
    if not strings:
        return []
    found = [strings[0]] if target in strings[0] else []
    return found + find_strings_with(strings[1:], target)


def count_files(directory_path):
    """Count files recursively. Each entry in each directory is visited once."""
    if os.path.isfile(directory_path):
        return 1
    if not os.path.isdir(directory_path):
        return 0
    total = 0
    for name in os.listdir(directory_path):
        path = os.path.join(directory_path, name)
        if os.path.isfile(path):
            total += 1
        elif os.path.isdir(path):
            total += count_files(path)
    return total


def find_infected_files(directory_path, extension=".encrypted"):
    """Return full paths for matching files in this tree."""
    if os.path.isfile(directory_path):
        return [directory_path] if directory_path.endswith(extension) else []
    if not os.path.isdir(directory_path):
        return []
    infected = []
    for name in os.listdir(directory_path):
        path = os.path.join(directory_path, name)
        if os.path.isfile(path) and path.endswith(extension):
            infected.append(path)
        elif os.path.isdir(path):
            infected.extend(find_infected_files(path, extension))
    return infected


if __name__ == "__main__":
    assert sum_list([1, 2, 3, 4]) == 10
    assert sum_list([]) == 0
    assert count_even([1, 2, 3, 4, 5, 6]) == 3
    assert find_strings_with(["hello", "world", "help"], "hel") == ["hello", "help"]
    for case, expected in [("case1_flat", 5), ("case2_nested", 4), ("case3_infected", 5)]:
        actual = count_files(os.path.join("test_cases", case))
        assert actual == expected, (case, actual)
    assert len(find_infected_files("test_cases/case1_flat")) == 0
    assert len(find_infected_files("test_cases/case2_nested")) == 0
    assert len(find_infected_files("test_cases/case3_infected")) == 3
    print("Test cases passed.")
    root = "breach_data"
    print("Total files:", count_files(root))
    infected = find_infected_files(root)
    print("Encrypted files:", len(infected))
    for department in ("Finance", "HR", "Sales", "Creative", "Marketing", "Operations"):
        matches = find_infected_files(os.path.join(root, department))
        if matches:
            print(f"{department}: {len(matches)} infected")
    print("Encrypted file paths:")
    for path in infected:
        print(path)
