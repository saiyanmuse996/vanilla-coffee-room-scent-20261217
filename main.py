"""Velvet Cafe: a vanilla-coffee simmer-pot room scent."""
from pathlib import Path

ENTRY = """Velvet Café — simmer-pot room scent
In a small saucepan combine 500 ml water, 18 g coarsely ground coffee, 1 split vanilla pod with seeds scraped in, 8 g dark brown sugar, 3 g cocoa nibs, 1 cinnamon stick, 2 lightly crushed cardamom pods, a 5 cm strip of orange peel and a pinch of salt.
Bring just to a simmer, never a rolling boil. Hold at the gentlest heat for 25 minutes, topping up with hot water if needed, then switch off and let the steam drift through the room. Strain, refrigerate, and re-simmer once the next day.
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
