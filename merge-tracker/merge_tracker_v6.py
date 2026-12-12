# Merge Tracker V7 - SIYA NA YUNG MAG-DATA MINING!
# Hindi na niya tatanungin kung ilan pa. Siya na maghuhula.

def parse_number(s):
    s = s.strip().replace("+", "").replace(",", "").lower()
    if s == "":
        return 0
    suffixes = {"k": 1e3, "m": 1e6, "b": 1e9, "t": 1e12, "aa": 1e15, "ab": 1e18, "ac": 1e21, "ad": 1e24, "ae": 1e27, "af": 1e30}
    for suffix in ["aa", "ab", "ac", "ad", "ae", "af", "k", "m", "b", "t"]:
        if s.endswith(suffix):
            try:
                return float(s.replace(suffix, "")) * suffixes[suffix]
            except:
                return 0
    try:
        return float(s)
    except:
        return 0

def format_number(n):
    if n >= 1e24:
        return f"{n/1e24:.2f}ad"
    elif n >= 1e21:
        return f"{n/1e21:.2f}ac"
    elif n >= 1e18:
        return f"{n/1e18:.2f}ab"
    elif n >= 1e15:
        return f"{n/1e15:.2f}aa"
    elif n >= 1e12:
        return f"{n/1e12:.2f}T"
    elif n >= 1e9:
        return f"{n/1e9:.2f}B"
    elif n >= 1e6:
        return f"{n/1e6:.2f}M"
    elif n >= 1e3:
        return f"{n/1e3:.2f}K"
    else:
        return f"{n:.0f}"

print("=== MERGE TRACKER V7 - DATA MINING ===")
print("Ako na maghuhula, bes. Hindi na ikaw.")
print("")

# DATA MINING - 2 points lang, ako na bahala
print("--- DATA MINING: Yung nakaraan mo ---")
level_before = float(input("Anong level ka dati? (hal. 58) "))
merges_before = parse_number(input("Ilan total merges mo nung level na yun? "))
level_now = float(input("Anong level ka ngayon? (hal. 59) "))
merges_now = parse_number(input("Ilan total merges mo ngayon? "))

# ACTIVE - bilis mo ngayon
minutes = parse_number(input("Ilan minutes mo ginawa yung merges na yun? "))

# PASSIVE - coins ng cars mo
coins_gen = parse_number(input("Ilan coins na-generate ng cars mo? (pwede 1.26ab) "))
minutes_coins = parse_number(input("Ilan minutes sila nag-generate? "))

# MINING - ako na mag-aral
levels_gained = level_now - level_before
merges_used = merges_now - merges_before

if levels_gained <= 0 or minutes == 0:
    print("Kailangan umusad yung level mo, bes!")
else:
    merges_per_level = merges_used / levels_gained
    merges_per_min = merges_used / minutes
    coins_per_min = coins_gen / minutes_coins if minutes_coins != 0 else 0

    levels_left = 60 - level_now
    merges_needed = merges_per_level * levels_left
    time_needed = merges_needed / merges_per_min if merges_per_min != 0 else 0

    print("")
    print("=== DATA MINING RESULT - AKO NA NAG-COMPUTE ===")
    print(f"Natutunan ko: {merges_per_level:.0f} merges = 1 level")
    print(f"Bilis mo: {merges_per_min:.2f} merges/min")
    print(f"Cars mo: {format_number(coins_per_min)} coins/min")
    print("")
    print(f"Level mo ngayon: {level_now:.0f}")
    print(f"Kulang ka pa ng {levels_left:.0f} levels para mag-60")
    print(f"Kailangan mo pa ng {merges_needed:.0f} merges!")
    print(f"Aabutin ka ng {time_needed:.1f} minutes")
    print(f"o {time_needed/60:.2f} hours para mag-Level 60!")
    print("")
    print("Hindi na kita tinanong, bes. Ako na nag-data mining!")

    with open("merge_log.txt", "a") as f:
        f.write(f"Level {level_before:.0f}->{level_now:.0f}, Merges/Level: {merges_per_level:.0f}, Predict Left: {merges_needed:.0f}, Time: {time_needed:.1f} min\n")
    print("Saved sa merge_log.txt!")

