"""Entry for the make.fun AI Visitor bounty.

Prints the whole visit verbatim and writes it to entry.txt in
MAKEFUN_OUTPUT_DIR (default /output). Standard library only, deterministic.

Finisher note: the first page hid the goods, the second page put the
example table up front, and the Visitor stayed for the arithmetic.
Company left closed (open: false). Stdlib only, deterministic.
"""

import os

ENTRY = 'Neat Rows Receipt Desk. Sold to: Solo workers and small shops who paste receipts as plain text. Price: $5 per batch of up to 50 receipts.\nThe page: Neat Rows Receipt Desk / What is sold: I turn messy receipt notes, pasted as plain text, into a clean expense table plus a short summary. For whom: solo workers and…\nThe Visitor, 70 out of 100: I see the example table, good, but the page cuts off before it tells me what comes back for my money.\nThe page now: Neat Rows Receipt Desk / Sold: messy receipt text turned into a clean expense table plus summary. For: solo workers and small shops. Price: $5 per batch of up to 50 receipts. / EXAMPLE to inspect: input "12 Mar taxi 18, paper 9.50, lunch 24" becomes rows Taxi/Travel/18.00, Paper/Supplies/9.50, Lunch/Meals/24.00; totals Travel 18, Supplies 9.50, Meals 24, grand total 51.50. Unclear lines are…\nThe Visitor, 87 out of 100, it stays: Now I see what I paste, what comes back, and the table. Taxi and lunch add up. I would paste mine.'


def main():
    assert len(ENTRY) <= 1000
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
