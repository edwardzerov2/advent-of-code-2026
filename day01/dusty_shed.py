import argparse
from collections import Counter
import json
import math

parser = argparse.ArgumentParser(prog="dusty-shed")
parser.add_argument("--all-ranking", action="store_true")
parser.add_argument("--worst", action="store_true")
parser.add_argument("--export-json", nargs="?", const="DEFAULT", metavar="FILE")
args = parser.parse_args()

with open("input.txt", encoding="utf-8") as f:
    counts = Counter(int(line.strip()) for line in f if line.strip())

if args.all_ranking:
    ranking = counts.most_common()
elif args.worst:
    ranking = counts.most_common()[:-4:-1]
else:
    ranking = counts.most_common(3)

for rank, (id_val, qty) in enumerate(ranking, 1):
    print(f"#{rank}: {id_val} ({qty}x)")

product = math.prod(id_val for id_val, _ in ranking)
print("Product:", product)

if args.export_json:
    default_name = (
        "all_ranking.json"
        if args.all_ranking
        else "worst_ranking.json" if args.worst else "top_ranking.json"
    )
    output_path = default_name if args.export_json == "DEFAULT" else args.export_json
    data = {
        "ranking": [{"rank": r, "id": i, "count": q} for r, (i, q) in enumerate(ranking, 1)],
        "product": product,
    }
    with open(output_path, "w", encoding="utf-8") as out:
        json.dump(data, out, indent=2)
