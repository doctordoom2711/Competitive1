from itertools import permutations

def print_permutations(s):
    for p in permutations(s):
        print("".join(p))

S = "ABC"
print_permutations(S)
