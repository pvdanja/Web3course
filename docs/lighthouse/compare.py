import json
from pathlib import Path

base = Path(r"H:\git\repos\Web3course\docs\lighthouse")


def load(name):
    with open(base / name, encoding="utf-8") as fh:
        return json.load(fh)


rows = []
for mode in ("desktop", "mobile"):
    for stage in ("before", "after"):
        data = load(f"{stage}-{mode}.json")
        cats = data["categories"]
        audits = data["audits"]
        rows.append(
            {
                "mode": mode,
                "stage": stage,
                "perf": round(cats["performance"]["score"] * 100),
                "seo": round(cats["seo"]["score"] * 100),
                "a11y": round(cats["accessibility"]["score"] * 100),
                "bp": round(cats["best-practices"]["score"] * 100),
                "fcp": audits["first-contentful-paint"]["numericValue"],
                "lcp": audits["largest-contentful-paint"]["numericValue"],
                "tbt": audits["total-blocking-time"]["numericValue"],
                "cls": audits["cumulative-layout-shift"]["numericValue"],
                "weight": audits["total-byte-weight"]["numericValue"],
                "requests": len(audits["network-requests"]["details"]["items"]),
            }
        )

for row in rows:
    print(
        f'{row["mode"]:8} {row["stage"]:7} perf={row["perf"]:3} seo={row["seo"]:3} '
        f'a11y={row["a11y"]:3} bp={row["bp"]:3} '
        f'LCP={row["lcp"] / 1000:.2f}s TBT={row["tbt"]:.0f}ms CLS={row["cls"]:.3f} '
        f'weight={row["weight"] / 1024:.0f}KB req={row["requests"]}'
    )

print()
for mode in ("desktop", "mobile"):
    before = next(r for r in rows if r["mode"] == mode and r["stage"] == "before")
    after = next(r for r in rows if r["mode"] == mode and r["stage"] == "after")
    print(
        f'{mode}: LCP {before["lcp"] / 1000:.2f} -> {after["lcp"] / 1000:.2f}s, '
        f'weight {before["weight"] / 1024:.0f} -> {after["weight"] / 1024:.0f} KB, '
        f'perf {before["perf"]} -> {after["perf"]}, seo {before["seo"]} -> {after["seo"]}, '
        f'a11y {before["a11y"]} -> {after["a11y"]}'
    )

# Оставшиеся неудачные аудиты после оптимизации
after = load("after-desktop.json")
for cat in ("seo", "accessibility", "best-practices"):
    print(f"\n== {cat} ==")
    for ref in after["categories"][cat]["auditRefs"]:
        audit = after["audits"][ref["id"]]
        if audit.get("score") is not None and audit["scoreDisplayMode"] != "notApplicable" and audit["score"] < 1:
            print(f' - {ref["id"]}: {audit["title"]}')
