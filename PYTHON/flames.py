# flames_game.py
# Simple FLAMES game implementation
# Mapping: F - Friends, L - Love, A - Affection, M - Marriage, E - Enemies, S - Siblings

import sys
import re

RELATIONSHIP_MAP = {
    "F": "Friends",
    "L": "Love",
    "A": "Affection",
    "M": "Marriage",
    "E": "Enemies",
    "S": "Siblings"
}

def clean_name(name: str) -> list:
    """
    Lowercase the name, remove non-letters (keeps only a-z),
    and return a list of characters.
    """
    s = re.sub(r'[^a-z]', '', name.lower())
    return list(s)

def remove_common_chars(list1: list, list2: list) -> (list, list):
    """
    Remove common characters between two lists (one-to-one).
    Example: list1 = ['a','b','b'], list2 = ['b','c'] -> result (['a','b'], ['c'])
    """
    l1 = list1[:]  # copies
    l2 = list2[:]
    i = 0
    while i < len(l1):
        ch = l1[i]
        if ch in l2:
            l1.pop(i)          # remove from l1
            l2.remove(ch)      # remove first occurrence from l2
            # do not increment i because list shifted
        else:
            i += 1
    return l1, l2

def compute_count(name1: str, name2: str) -> int:
    """Return the number used for FLAMES elimination (remaining letters count)."""
    l1 = clean_name(name1)
    l2 = clean_name(name2)
    l1, l2 = remove_common_chars(l1, l2)
    return len(l1) + len(l2)

def flames_result(name1: str, name2: str) -> (str, str):
    """
    Compute FLAMES result.
    Returns a tuple: (single-letter code, relationship string)
    """
    count = compute_count(name1, name2)

    # Edge case: if count is 0 (exact same letters / names after cleaning)
    if count == 0:
        return "S", "Siblings"  # traditional choice: S (Siblings) for zero

    flames = list("FLAMES")  # working list of letters

    # elimination process
    index = 0
    while len(flames) > 1:
        # (count-1) steps ahead from current index (because counting includes current position)
        # compute removal index using modulo
        remove_idx = (index + count - 1) % len(flames)
        flames.pop(remove_idx)
        # next round starts from the same index position (the item after removed one)
        index = remove_idx % len(flames)

    final_letter = flames[0]
    return final_letter, RELATIONSHIP_MAP[final_letter]

def pretty_play(name1: str, name2: str):
    """Play and print a friendly summary."""
    code, relation = flames_result(name1, name2)
    count = compute_count(name1, name2)
    print(f"Name 1: {name1}")
    print(f"Name 2: {name2}")
    print(f"Remaining letter count (after removing common letters): {count}")
    print(f"FLAMES result: {code} -> {relation}")

if __name__ == "__main__":
    # Accept names from command line or input
    if len(sys.argv) == 3:
        n1, n2 = sys.argv[1], sys.argv[2]
    else:
        n1 = input("Enter name 1: ").strip()
        n2 = input("Enter name 2: ").strip()

    pretty_play(n1, n2)

