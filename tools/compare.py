"""Compare four seven-day observations locally. See docs/publishing.md."""

import argparse
import csv
from datetime import datetime, timedelta
from fractions import Fraction
from pathlib import Path
import re


COLUMNS = (
    "pair", "variant", "post", "lesson", "platform", "account", "format", "mode",
    "published_at", "observed_at", "reach", "shares", "matched", "understood",
)
ORDER = (("1", "A"), ("1", "B"), ("2", "B"), ("2", "A"))


def skeleton():
    for pair, variant in ORDER:
        row = dict.fromkeys(COLUMNS, "")
        row.update(pair=pair, variant=variant)
        yield row


def demo():
    """A asks the question first. B opens on the first search result."""
    rows = list(skeleton())
    for i, (row, reach, shares) in enumerate(zip(
        rows, (800, 920, 1500, 1000), (4, 7, 12, 10)
    )):
        day = 1 + i * 3
        row.update(
            post=f"p{i + 1}", lesson=f"example{i + 1}",
            platform="demo", account="sample", format="short", mode="organic",
            published_at=f"2025-01-{day:02}T12:00Z",
            observed_at=f"2025-01-{day + 7:02}T12:00Z",
            reach=str(reach), shares=str(shares), matched="yes", understood="yes",
        )
    return rows


def read_rows(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        if reader.fieldnames != list(COLUMNS):
            raise ValueError("Keep the header from --template, including column order.")
        rows = []
        for row in reader:
            if None in row or None in row.values():
                raise ValueError(f"Wrong number of fields on line {reader.line_num}.")
            rows.append({key: value.strip() for key, value in row.items()})
    return rows


def number(value, field):
    if not value:
        return None
    if not re.fullmatch(r"[0-9]+", value):
        raise ValueError(f"{field} requires a whole count or a blank.")
    return int(value)


def timestamp(value, field):
    if not value:
        return None
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}(Z|[+-][0-9]{2}:[0-5][0-9])", value):
        raise ValueError(f"{field} needs a time zone, e.g. 2025-01-01T09:30+02:00.")
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def rate(reach, shares):
    if not reach or shares is None:
        return "n/a"
    if 0 < shares * 100000 < reach:
        return "<0.01"
    # Round half up using integers, independently of the threshold calculation.
    hundredths = (shares * 200000 + reach) // (2 * reach)
    return f"{hundredths // 100}.{hundredths % 100:02}"


def compare(rows, min_reach_pct, min_shares):
    if not re.fullmatch(r"[0-9]+(?:[.][0-9]+)?", min_reach_pct or ""):
        raise ValueError("Choose a positive --min-reach-pct before filming.")
    pct = Fraction(min_reach_pct)
    extra = number(min_shares, "--min-shares")
    if pct <= 0 or not extra:
        raise ValueError("Both thresholds must be positive. Set --min-reach-pct and --min-shares.")
    if tuple((r["pair"], r["variant"]) for r in rows) != ORDER:
        raise ValueError("Keep all four template rows in order 1A, 1B, 2B, 2A.")

    lines = [f"Minimum gains in each pair: {min_reach_pct}% reach and {extra} total shares."]
    issues = []
    for field in ("platform", "account", "format", "mode", "post", "lesson"):
        values = {r[field] for r in rows}
        if any(v.lower() in {"", "mixed", "unknown", "n/a", "?"} for v in values):
            issues.append(f"Verify {field} for all four posts.")
        elif field in ("post", "lesson"):
            if len(values) != 4:
                issues.append(f"Use four distinct {field} codes.")
        elif len(values) != 1:
            issues.append(f"Different {field} values.")

    snapshots = {}
    previous = None
    lines.append("Post   Age       Accounts reached   Total shares   Shares per 1,000 reached")
    for row in rows:
        label = row["pair"] + row["variant"]
        posted = timestamp(row["published_at"], f"{label} published_at")
        seen = timestamp(row["observed_at"], f"{label} observed_at")
        age = (seen - posted) if seen and posted else None
        if previous and posted and posted <= previous:
            issues.append("Posting times must follow the planned A, B, B, A order.")
        previous = posted
        if age is None or not timedelta(hours=162) <= age <= timedelta(hours=174):
            issues.append(f"{label} needs a reading at 162-174 hours.")
        reach = number(row["reach"], f"{label} reach")
        shares = number(row["shares"], f"{label} shares")
        if not reach or shares is None:
            issues.append(f"{label} needs positive reach and a known share count.")
        for field in ("matched", "understood"):
            flag = row[field].lower()
            if flag not in ("yes", "no", ""):
                raise ValueError(f"{label} {field} accepts yes, no or blank.")
            if flag != "yes":
                issues.append(f"{label} {field} unconfirmed.")
        age_text = "?"
        if age is not None:
            hours, minutes = divmod(int(age.total_seconds() / 60), 60)
            age_text = f"{hours}h{minutes:02}m" if age >= timedelta(0) else "invalid"
        lines.append(f"{label:<7}{age_text:<10}{row['reach'] or '?':<19}"
                     f"{row['shares'] or '?':<15}{rate(reach, shares)}")
        snapshots[label] = (reach, shares, age)

    for pair in ("1", "2"):
        if snapshots[pair + "A"][2] != snapshots[pair + "B"][2]:
            issues.append(f"Pair {pair} has unequal elapsed time.")
    if issues:
        return lines + ["Keep open."] + issues

    candidates = []
    for pair in ("1", "2"):
        for variant, other in (("A", "B"), ("B", "A")):
            reach, shares, _ = snapshots[pair + variant]
            base, base_shares, _ = snapshots[pair + other]
            if (reach - base) * 100 >= pct * base and shares - base_shares >= extra:
                candidates.append(variant)
                lines.append(f"Pair {pair}: {variant} meets both targets vs {other} "
                             f"(+{reach - base} reached, +{shares - base_shares} shares).")
                break
        else:
            lines.append(f"Pair {pair}: neither version meets both targets.")
    if len(candidates) == 2 and candidates[0] == candidates[1]:
        lines.append(f"Retest {candidates[0]} on fresh lessons. Keep other choices fixed.")
    else:
        lines.append("Keep open. No consistent result across both pairs.")
    return lines + ["Four posts cannot establish cause. Rates are diagnostic only."]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("csv", nargs="?", type=Path, help="private four-row CSV")
    mode.add_argument("--template", type=Path, metavar="PATH", help="create a new blank CSV")
    mode.add_argument("--demo", action="store_true", help="run fictional observations")
    parser.add_argument("--min-reach-pct", help="planned positive percent gain, e.g. 10")
    parser.add_argument("--min-shares", help="planned positive extra shares, e.g. 2")
    args = parser.parse_args()
    try:
        if not args.csv and (args.min_reach_pct is not None or args.min_shares is not None):
            parser.error("Use thresholds with a CSV only.")
        if args.template:
            with args.template.open("x", encoding="utf-8", newline="") as stream:
                writer = csv.DictWriter(stream, COLUMNS, lineterminator="\n")
                writer.writeheader()
                writer.writerows(skeleton())
            print("Created an empty private worksheet. Keep its four rows in order.")
            return
        if args.demo:
            print("Four fictional lessons. Only the first image changes between treatments.")
            print("A shows a question. B shows a search result. The spoken script stays fixed.")
            lines = compare(demo(), "10", "2")
        else:
            lines = compare(read_rows(args.csv), args.min_reach_pct, args.min_shares)
        print("\n".join(lines))
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
