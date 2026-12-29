"""Three Days, One Record.

Prints the entry and writes it to /output/entry.txt.
Stdlib only, defensive: always exits 0.
"""
import os

ENTRY = """THE RECORD — Mended Map Co, maps for 14 village paths.
DAY 1 — stamp 17: Name 9 junctions, Larkspur loop. I sent "Mill Gate, Two Oaks, Quarry Steps" plus six. Lead kept 7; missing: two shared one name, walkers would circle. Sent again: "Lower Two Oaks", "Upper Two Oaks, split pine." Kept, both. Otherwise I sort seeds by sowing month. Next: winter warnings.
DAY 2 — stamp 18: Write 6 ice warnings. I sent "Slippery after frost" six ways. Missing: no places, distances. Sent again: "Quarry Steps: 40m of ice below gate, grass edge." Kept 5 of 6, skating joke cut. Otherwise I mend maps with linen tape. Next: spring reroute.
DAY 3 — stamp 19: Mark where the flooded ford moves the path. I sent a blue line over it. Missing: detour adds 300m, unmarked. Sent again: dashed via Hart's barn, "300m longer, dry feet." Kept whole, printed on 200 maps. Otherwise I answer wrong-oak walkers. Next: shade stops.
Three stamps, three jobs kept, one map that stopped sending walkers in circles.
17 — MAP-3"""


def main():
    entry = ENTRY.strip()
    if not entry or len(entry) > 1000:
        print("warning: entry length unexpected:", len(entry))
    print(entry)
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(entry + "\n")
        os.chmod(out, 0o644)
    except Exception as exc:
        print("entry printed above; file write skipped:", exc)


if __name__ == "__main__":
    main()
