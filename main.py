import os

ENTRY = """Unpaid invoices only (Google Sheets)
Paste in F2. A2:B = invoice ID, amount. D2:D = paid IDs.
=IFERROR(SORT(FILTER(A2:B,A2:A<>"",ISNA(MATCH(A2:A,D2:D,0))),1,TRUE),"All paid")
Spills invoices whose ID is absent from the paid list, sorted by ID; blanks drop out, "All paid" if none remain.

Example
A:B invoices | D paid | F:G result
101 240 | 102 | 101 240
102 85 | 105 | 103 310
103 310 |   | 104 75
104 75 |   |
105 190 |   |
(blank) |   |

When to use: weekly, instead of cross-checking hundreds of invoices against payments by eye or VLOOKUP-and-delete. Paste once; the chase list rebuilds itself as payments land.

Error checklist
- Paid invoice still shows: ID is text in one list, a number in the other, so MATCH misses it. Fix: same type in both ID columns.
- Header row appears: ranges slipped to row 1. Fix: start at row 2, as written.
- #REF!: stray values in F:G block the spill. Fix: clear below and right of F2.
- Amounts will not total: B holds text. Fix: convert B to numbers.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
