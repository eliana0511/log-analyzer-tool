import argparse
from collections import Counter
from datetime import datetime

def parse_line(line: str):
    """
    Expected formats (either works):
      2026-02-14 ERROR Something happened
      2026-02-14T17:00:00 ERROR Something happened
    """
    parts = line.strip().split(" ", 2)
    if len(parts) < 3:
        return None

    ts_str, level, message = parts[0], parts[1], parts[2]

    # Try date or datetime
    ts = None
    for fmt in ("%Y-%m-%d", "%Y-%m-%dT%H:%M:%S"):
        try:
            ts = datetime.strptime(ts_str, fmt)
            break
        except ValueError:
            continue

    return (ts, level, message)

def analyze(file_path: str, level_filter: str | None, top_n: int):
    level_counts = Counter()
    message_counts = Counter()

    total_lines = 0
    matched_lines = 0

    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            total_lines += 1
            parsed = parse_line(line)
            if not parsed:
                continue

            _, level, message = parsed
            level_counts[level] += 1

            if level_filter is None or level == level_filter:
                matched_lines += 1
                message_counts[message] += 1

    return total_lines, matched_lines, level_counts, message_counts.most_common(top_n)

def main():
    parser = argparse.ArgumentParser(description="Log Analyzer Tool (Python CLI)")
    parser.add_argument("--file", required=True, help="Path to log file")
    parser.add_argument("--level", default=None, help="Filter by level (e.g., ERROR, WARN, INFO)")
    parser.add_argument("--top", type=int, default=5, help="Top N messages to show (default: 5)")
    args = parser.parse_args()

    total, matched, level_counts, top_messages = analyze(args.file, args.level, args.top)

    print("\n=== Log Analyzer Summary ===")
    print(f"File: {args.file}")
    print(f"Total lines read: {total}")
    print(f"Matched lines ({'ALL' if args.level is None else args.level}): {matched}")

    print("\n--- Level Counts ---")
    for level, count in level_counts.most_common():
        print(f"{level}: {count}")

    print("\n--- Top Messages ---")
    if not top_messages:
        print("(none)")
    else:
        for msg, count in top_messages:
            print(f"{count}x  {msg}")

if __name__ == "__main__":
    main()
