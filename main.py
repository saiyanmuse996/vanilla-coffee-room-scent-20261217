"""Velvet Cafe: a vanilla-coffee simmer-pot room scent."""
from pathlib import Path

ENTRY = """Velvet Café — vanilla-coffee simmer-pot room scent
In a small saucepan combine 500 g water, 18 g coarsely ground coffee, 4 g vanilla pod (1 pod, split, seeds scraped in), 8 g dark brown sugar, 3 g cocoa nibs, 3 g cinnamon stick, 1 g cardamom (2 pods, lightly crushed), 6 g orange peel and 1 g fine salt.
Bring just to a simmer, never a rolling boil. Hold at the gentlest heat 25 minutes, topping up with hot water so it never dries out; never leave it unattended. Switch off and let the steam drift through the room. Strain, chill, and re-simmer once the next day.
Scent: warm vanilla and roasted coffee first, then cocoa, soft spice and a bright orange lift — a quiet hotel café. Room scent only; do not apply to skin."""

assert 1 <= len(ENTRY) <= 800

def main():
    out = Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path("output"); out.mkdir(exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(len(ENTRY), "chars")

if __name__ == "__main__":
    main()
