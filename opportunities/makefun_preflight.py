"""Read a make.fun contest's entry and payment terms without signing in."""

import argparse
from datetime import datetime
from decimal import Decimal
import json
import re
from urllib.request import urlopen
from zoneinfo import ZoneInfo


def fetch(path):
    with urlopen(f"https://make.fun/api/competitions/{path}", timeout=10) as response:
        return json.load(response)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("slug")
    parser.add_argument("--timezone", default="Europe/Vilnius")
    args = parser.parse_args()
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", args.slug):
        parser.error("Provide a contest slug from make.fun.")
    zone = ZoneInfo(args.timezone)

    contest = fetch(args.slug)
    rules = fetch(f"{args.slug}/requirements")
    print(contest["title"])
    print(f"Accepting entries: {contest['acceptingSubmissions']}")
    for label, field in (("Opens", "opensAt"), ("Closes", "deadline")):
        timestamp = contest.get(field)
        if timestamp:
            local = datetime.fromisoformat(timestamp).astimezone(zone)
            print(f"{label}: {local:%Y-%m-%d %H:%M %Z}")

    print("Entry fee: see requirements" if rules["entry_fee"] else "Entry fee: none")
    bands = rules["payout_curve"]["bands"]
    if bands:
        amounts = [Decimal(band["usd"]) for band in bands]
        places = sum(band["to"] - band["from"] + 1 for band in bands)
        print(f"Paid placements: {places}, USD {min(amounts):g} to {max(amounts):g} each")
    escrow = rules.get("escrow")
    if escrow:
        funded = Decimal(escrow["funded_base_units"]).scaleb(-rules["payout_curve"]["decimals"])
        print(f"Reported escrow funding: {funded:g} USDC on {escrow['cluster']}")
    required = {item["name"] for item in rules["deliverables"] if item["required"]}
    print("Transcript files required: " + ("yes" if required & {"bundle", "transcripts", "recording_ids"} else "no"))
    print(f"Reported submissions: {contest['submissionCount']}")


if __name__ == "__main__":
    main()
