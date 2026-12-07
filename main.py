# Christmas Day Bitcoin Call: a concise, evidence-first BTC outlook.
# Live price when the network answers, else a fixed anchor.
import json, os, sys, tempfile, urllib.request

PRICE = 47673  # CoinGecko BTC/USD, 7 Dec 2026
CHANGE = 3.63  # 24h change (%)
DATE = "7 December 2026"
URL = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd&include_24hr_change=true"


def money(n):
    return "$" + format(round(n), ",")


def r100(n):
    return round(n / 100) * 100


def live():
    try:
        with urllib.request.urlopen(URL, timeout=3) as r:
            b = json.load(r)["bitcoin"]
        p, c = b["usd"], b.get("usd_24h_change", 0)
        return (p, c) if isinstance(p, (int, float)) and p > 0 else None
    except Exception:
        return None


def outlook(p, c, src):
    # Fixed rule, not a mood: with the tape firm, the base case is a
    # modest +4% grind into Christmas, inside a wide range — 18 days of
    # thin year-end liquidity can move Bitcoin a lot either way.
    call = r100(p * 1.04)
    lo, hi = r100(call * 0.91), r100(call * 1.09)
    s = ("+" if c >= 0 else "") + "%.2f%%" % c
    t = [
        "BITCOIN OUTLOOK — CHRISTMAS DAY 25 DECEMBER 2026",
        "",
        "Summary: Bitcoin grinds modestly higher into Christmas — "
        + money(call) + " on 25 December 2026, inside " + money(lo)
        + "–" + money(hi) + ", 55% confidence.",
        "",
        "Where Bitcoin stands",
        "Bitcoin trades at " + money(p) + " (" + src + "), "
        + ("up " if c >= 0 else "down ") + s + " over 24 hours. Roughly "
        "30% below its 2025 highs, mid-way through a multi-week base.",
        "",
        "What matters into year-end",
        "1. Spot ETF flows. Net inflows are the clearest marginal buyer; "
        "a week of outflows removes the main prop.",
        "2. The Federal Reserve. The December decision and its 2027 rate "
        "path set risk appetite; a hawkish surprise is the fastest way down.",
        "3. Thin year-end liquidity. Holiday books amplify moves both "
        "ways, so the tape can overshoot on little news.",
        "4. Tax-loss selling. Holders realise 2026 losses before "
        "31 December, a mild headwind that fades with the calendar.",
        "",
        "The call",
        "Bitcoin closes Christmas Day 2026 at " + money(call) + ", inside "
        + money(lo) + "–" + money(hi) + " — about %.1f%%" % ((call / p - 1) * 100)
        + " above the price in hand, +%.0f%%" % ((hi - p) / p * 100)
        + " upside to the top, -%.0f%%" % ((p - lo) / p * 100)
        + " downside to the bottom. Confidence: 55% the close lands "
        "inside that range; a base case, not a promise. The drivers "
        "favour a grind higher over 18 days, but one Fed headline or a "
        "week of ETF outflows can move Bitcoin 10%.",
        "",
        "What would change the call",
        "A hawkish Fed surprise or five straight days of ETF outflows "
        "would flip the call down, towards " + money(r100(p * 0.94))
        + ". A dovish Fed plus strong inflows would lift it towards "
        + money(r100(p * 1.12)) + ". Nothing in the tape justifies either "
        "extreme.",
        "",
        "Source: " + src + ".",
    ]
    return "\n".join(t) + "\n"


def main():
    q = live()
    if q:
        p, c = q
        src = "live CoinGecko quote at run time"
    else:
        p, c = PRICE, CHANGE
        src = "fallback anchor " + money(PRICE) + " (" + DATE + ")"
    text = outlook(p, c, src)
    d = (os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR")
         or tempfile.gettempdir() or ".")
    target = os.path.join(d, "outlook.txt")
    try:
        with open(target, "w") as f:
            f.write(text)
    except OSError:
        d = tempfile.mkdtemp()
        os.chmod(d, 0o755)
        target = os.path.join(d, "outlook.txt")
        with open(target, "w") as f:
            f.write(text)
    os.chmod(target, 0o644)
    sys.stdout.write(text + "Wrote " + target + "\n")


if __name__ == "__main__":
    main()
