from pathlib import Path

root = Path(r"H:\git\repos\Web3course\ClientApp\public\img")

before = 0
after = 0
for path in sorted(root.iterdir()):
    if path.suffix.lower() in {".png", ".jpg", ".jpeg"}:
        before += path.stat().st_size
    elif path.suffix.lower() == ".webp":
        after += path.stat().st_size

print(f"before raster: {before / 1024:.0f} KB")
print(f"after webp:    {after / 1024:.0f} KB")
print(f"economy:       {100 - after * 100 / before:.0f}%")

dist = Path(r"H:\git\repos\Web3course\ClientApp\dist\assets")
js = sum(p.stat().st_size for p in dist.glob("*.js"))
print(f"dist js total: {js / 1024:.0f} KB")
