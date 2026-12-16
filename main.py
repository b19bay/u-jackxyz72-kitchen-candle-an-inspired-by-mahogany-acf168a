import os

ENTRY = "Mahogany Teakwood Kitchen Candle (200g, 10% load): Melt 180g soy-coconut wax in a double boiler to 75C. Off heat at 70C, stir in 20g fragrance oil slowly for 2 full minutes: rich mahogany 7g, black teakwood 6g, dark oak 4g, frosted lavender 3g (20g total; use a 0.01g scale). Centre a cotton wick rated for a 75mm jar in a clean, dry 250ml heatproof jar and warm the jar to about 40C. Pour at 60C in one slow stream, tap out bubbles, and leave undisturbed 24 hours at room temperature. Trim wick to 5mm, cap, and cure 10 days before first burn for full throw. Burn 2-3 hours first time so the melt pool reaches the edge; never over 4 hours, never unattended, keep from drafts, children and pets, and stop with 10mm wax left. If it tunnels, foil-wrap the rim for one burn; if it mushrooms, trim shorter. Record pour weight and room temperature. Label with date, wax, load and wick size; store capped away from sunlight, and test one candle before gifting or selling any batch."


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
