# Cryptarithmetic Puzzle using CSP (Backtracking)

from itertools import permutations

letters = 'SENDMORY'
digits = range(10)

def solve():
    for perm in permutations(digits, len(letters)):
        s, e, n, d, m, o, r, y = perm

        # Leading digits cannot be zero
        if s == 0 or m == 0:
            continue

        send = 1000*s + 100*e + 10*n + d
        more = 1000*m + 100*o + 10*r + e
        money = 10000*m + 1000*o + 100*n + 10*e + y

        if send + more == money:
            print("\nSolution for SEND + MORE = MONEY:")
            print(f"S={s}, E={e}, N={n}, D={d}, M={m}, O={o}, R={r}, Y={y}")
            print(f"{send} + {more} = {money}")
            return

solve()