from pathlib import Path

root = Path(__file__).parent

files = list(root.rglob("*.webp"))

# Safety check: only delete .webp files that already have a .png counterpart
to_delete = []
without_png = []

for file in files:
    if file.with_suffix(".png").exists():
        to_delete.append(file)
    else:
        without_png.append(file)

print(f"Found .webp files: {len(files)}")
print(f"  with a .png counterpart (to delete): {len(to_delete)}")
print(f"  WITHOUT a .png counterpart (skipping): {len(without_png)}")

for file in without_png:
    print(f"SKIPPING (no png): {file}")

if to_delete:
    answer = input("\nDelete .webp files that have a .png counterpart? (y/n): ").strip().lower()
    if answer == "y":
        for file in to_delete:
            try:
                file.unlink()
                print(f"Deleted: {file.name}")
            except Exception as e:
                print(f"ERROR: {file} -> {e}")
    else:
        print("Cancelled, nothing was deleted.")