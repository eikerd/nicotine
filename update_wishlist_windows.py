import json
from pathlib import Path

# Path to Nicotine+ config (Windows path via WSL)
config_path = Path(
    "/mnt/c/Users/SUZEEBOX/AppData/Roaming/nicotine/config/config"
)

# Local text file with your wishlist (in your repo directory)
wishlist_file = Path(__file__).parent / "wishlist.txt"

# Load config JSON
with config_path.open("r", encoding="utf-8") as f:
    cfg = json.load(f)

# Make sure the autosearch key exists
cfg.setdefault("autosearch", [])

# Read local wishlist.txt
if wishlist_file.exists():
    with wishlist_file.open("r", encoding="utf-8") as f:
        items = [line.strip() for line in f if line.strip()]
else:
    items = []

# Merge new items into autosearch
for item in items:
    if item not in cfg["autosearch"]:
        print(f"➕ Adding: {item}")
        cfg["autosearch"].append(item)

# Save config back
with config_path.open("w", encoding="utf-8") as f:
    json.dump(cfg, f, indent=2)

print("✅ Nicotine+ autosearch updated!")