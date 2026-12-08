"""AI Shorts formula entry: writes the locked hook+caption+retention formula to /output/entry.txt."""
import os

ENTRY = "0-2:06:00 alarm+wallet↑.'It farmed as I slept—a move lied.'Loop:which? Caps word-by-word,Anton Bold low;yellow $+verbs=proof. 2-9:02:00 claim;9-16:03:30 swap;16-22:05:00 fee-x2(re-hook);22-30:balance+'repay tomorrow?'=frame1 loop,daily. Runway Gen4 9:16,11Labs1.1x,CapCut,-14LUFS"


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
