# 🐬 BES QUEST - Proofreading Game - VERSION 3!
# Star: Dolly the Dolphin - Doraemon Blue, Unisex!
# Gamified learning - XP + Streak + Lives + Levels
# Created by Bes + Dolly
# Part of projects-ni-bes!

import json, os, datetime, random

SAVE_FILE = "bes_quest_save.json"

def load_save():
    if os.path.exists(SAVE_FILE):
        try:
            with open(SAVE_FILE) as f:
                return json.load(f)
        except:
            pass
    return {"xp": 0, "level": 1, "streak": 0, "last_date": "", "played": 0}

def save_save(data):
    with open(SAVE_FILE, "w") as f:
        json.dump(data, f)

QUESTIONS = [
    # LEVEL 1 - Baby Bes
    {"level": 1, "q": "noli me tangere is a novel.", "ask": "What is wrong, bes?",
     "choices": ["A) No capital at the start", "B) No period", "C) Double space"],
     "answer": "A", "why": "Start of a sentence should be capitalized! Noli, not noli!"},
    {"level": 1, "q": "Hello World", "ask": "What is missing, bes?",
     "choices": ["A) Capital", "B) Period at the end", "C) Space"],
     "answer": "B", "why": "A sentence needs a period at the end!"},
    {"level": 1, "q": "Jose  Rizal", "ask": "What is wrong, bes?",
     "choices": ["A) No capital", "B) Double space!", "C) No period"],
     "answer": "B", "why": "Double space — only one space needed!"},
    # LEVEL 2 - Junior Bes
    {"level": 2, "q": "jose rizal wrote noli me tangere.", "ask": "What is the main error, bes?",
     "choices": ["A) Should be Jose Rizal and Noli Me Tangere", "B) Should have no period", "C) Should have double space"],
     "answer": "A", "why": "Names and titles are proper nouns — always capitalize!"},
    {"level": 2, "q": "the the book is good.", "ask": "What is wrong, bes?",
     "choices": ["A) No capital", "B) Repeated word 'the the'", "C) No period"],
     "answer": "B", "why": "You repeated 'the' — only one needed!"},
    {"level": 2, "q": "Hello.World", "ask": "What is wrong, bes?",
     "choices": ["A) No space after period", "B) No capital", "C) Double space"],
     "answer": "A", "why": "After a period, add a space! Hello. World!"},
    # LEVEL 3 - Senior Bes
    {"level": 3, "q": "I already eat.", "ask": "What is wrong, bes? Common Filipino English error!",
     "choices": ["A) Should be 'I already ate.'", "B) Should be 'I already eating.'", "C) It is correct"],
     "answer": "A", "why": "'Already' means past tense — use 'ate', not 'eat'!"},
    {"level": 3, "q": "Naglalaro sila ng 5pm.", "ask": "What is wrong, bes? Tagalog!",
     "choices": ["A) Should be 'nang 5pm', not 'ng 5pm'", "B) Should be 'na 5pm'", "C) It is correct"],
     "answer": "A", "why": "'Nang' is for time! 'Ng' is for possession! Nang 5pm!"},
    {"level": 3, "q": "Open the light.", "ask": "What is wrong, bes? Filipino English!",
     "choices": ["A) Should be 'Turn on the light.'", "B) Should be 'Open the lamp.'", "C) It is correct"],
     "answer": "A", "why": "'Open' is for doors! For lights, use 'turn on'!"},
    # LEVEL 4 - Master Bes
    {"level": 4, "q": "poster.png for print, color RGB", "ask": "What is wrong, bes? Graphics!",
     "choices": ["A) Should be PDF + CMYK for print", "B) Should be PNG + RGB only", "C) It is correct"],
     "answer": "A", "why": "For print, use PDF and CMYK! RGB will shift colors when printed!"},
    {"level": 4, "q": "facebook_post.pdf, color CMYK", "ask": "What is wrong, bes?",
     "choices": ["A) Should be PNG/JPG + RGB for web", "B) Should be PDF + CMYK still", "C) It is correct"],
     "answer": "A", "why": "For Facebook, use PNG/JPG and RGB! CMYK on screen shifts colors!"},
    {"level": 4, "q": "Title left-aligned, list centered", "ask": "What is wrong with the layout, bes?",
     "choices": ["A) Reversed! Title should be centered, list should be left-justified", "B) It is correct", "C) Both should be centered"],
     "answer": "A", "why": "Header — centered! List — left-justified for readability!"},
    # LEVEL 5 - LEGEND BES - NEW! Graphics Pro!
    {"level": 5, "q": "Poster for print, DPI is 72", "ask": "What is wrong, bes? DPI to!",
     "choices": ["A) For print, DPI should be 300, not 72", "B) 72 DPI is correct for print", "C) DPI does not matter"],
     "answer": "A", "why": "Bes, 72 DPI is for screen only! For print, use 300 DPI or it will look blurry / pixelated!"},
    {"level": 5, "q": "Poster for print, no bleed, design goes to the edge", "ask": "What is wrong, bes? Bleed to!",
     "choices": ["A) Need 3mm bleed - extend design beyond trim edge", "B) No bleed is fine", "C) Bleed is only for Facebook posts"],
     "answer": "A", "why": "Bes, bleed is extra design beyond the cut line! Without 3mm bleed, you will get white edges after cutting!"},
    {"level": 5, "q": "Text is right at the edge of the poster, 0mm margin", "ask": "What is wrong, bes? Margin to!",
     "choices": ["A) Need safe margin - keep text at least 5mm inside", "B) Text at edge is fine", "C) Margin is only for books"],
     "answer": "A", "why": "Bes, keep text inside the safe zone! If text is at the edge, it might get cut off!"},
    {"level": 5, "q": "Important logo is in the bleed area, outside safe zone", "ask": "What is wrong, bes? Safe Zone to!",
     "choices": ["A) Logo might get cut! Move it inside safe zone", "B) Logo in bleed is correct", "C) Safe zone does not matter"],
     "answer": "A", "why": "Bes, safe zone is where important content must stay! Bleed area will be cut off!"},
    {"level": 5, "q": "Tarpaulin 3x5 feet, file is 72 DPI", "ask": "What is wrong, bes? Large format to!",
     "choices": ["A) For large tarpaulin, 72-150 DPI is OK because viewed from far", "B) Must be 300 DPI always", "C) DPI does not matter for tarpaulin"],
     "answer": "A", "why": "Bes, tarpaulin is viewed from far! 72-150 DPI is enough. 300 DPI will make the file too heavy!"},
    {"level": 5, "q": "Calling card, text is 6pt, very small", "ask": "What is wrong, bes?",
     "choices": ["A) Too small! Minimum 7-8pt for print, or it will be unreadable", "B) 6pt is perfect", "C) Font size does not matter"],
     "answer": "A", "why": "Bes, 6pt is too small for print! People cannot read it. Use at least 7-8pt for small text!"},
]

def get_level_name(level):
    names = {1: "Baby Bes 🐬", 2: "Junior Bes 📚", 3: "Senior Bes 🔥", 4: "Master Bes 👑", 5: "LEGEND Bes 💎"}
    return names.get(level, f"Level {level} 💎")

data = load_save()
today = datetime.date.today().isoformat()

print("=" * 50)
print("🐬 BES QUEST - Proofreading Game! VERSION 3!")
print("Star: Dolly the Dolphin - Doraemon Blue!")
print("=" * 50)
print("🐬 Dolly: 'Hi, bes! I am Dolly! Let's go on a quest!'")
print(f"👤 You: {get_level_name(data['level'])}")
print(f"⭐ XP: {data['xp']} | 🔥 Streak: {data['streak']} days | 🎮 Quests: {data['played']}")

if data["last_date"] != today:
    yesterday = (datetime.date.today() - datetime.timedelta(days=1)).isoformat()
    if data["last_date"] == yesterday:
        data["streak"] += 1
        print(f"🔥 Streak continues, bes! {data['streak']} days!")
    elif data["last_date"] != "":
        print(f"😭 Streak broken, bes! Back to 1 today!")
        data["streak"] = 1
    else:
        data["streak"] = 1
    data["last_date"] = today

my_qs = [q for q in QUESTIONS if q["level"] <= data["level"]]
if data["level"] >= 5:
    my_qs = QUESTIONS
random.shuffle(my_qs)
my_qs = my_qs[:5]

lives = 3
xp_gained = 0
correct = 0

print("\n--- QUEST START, BES! 5 questions! Lives: 🐬🐬🐬 ---")
print("🐬 Dolly: 'You can do it, bes!'")

for i, q in enumerate(my_qs, 1):
    print(f"\nQuestion {i}/5 - Level {q['level']}:")
    print(f"📝 \"{q['q']}\"")
    print(f"{q['ask']}")
    for c in q["choices"]:
        print(f"   {c}")
    ans = input("Your answer, bes (A/B/C): ").strip().upper()
    if ans == q["answer"]:
        print("✅ CORRECT, BES! +10 XP! 🎉")
        print(f"🐬 Dolly: 'Great job, bes!'")
        print(f"   Why: {q['why']}")
        xp_gained += 10
        correct += 1
    else:
        lives -= 1
        print(f"❌ WRONG, BES! Correct answer: {q['answer']}")
        print(f"   Why: {q['why']}")
        print(f"   Lives: {'🐬' * lives}{'🖤' * (3-lives)}")
        if lives == 0:
            print("\n💔 OUT OF LIVES, BES! Come back tomorrow!")
            print("🐬 Dolly: 'Rest first, bes! See you tomorrow!'")
            break

data["xp"] += xp_gained
data["played"] += 1
print("\n" + "=" * 50)
print("QUEST DONE, BES! 🎉")
print(f"🐬 Dolly: 'Quest complete, bes!'")
print(f"✅ Correct: {correct}/5")
print(f"⭐ XP gained: +{xp_gained} XP!")
print(f"⭐ Total XP: {data['xp']}")
print(f"🔥 Streak: {data['streak']} days")

new_level = data["xp"] // 50 + 1
if new_level > data["level"]:
    data["level"] = new_level
    print(f"\n🎉 LEVEL UP, BES!!! You are now {get_level_name(new_level)}!!!")
    print(f"🐬 Dolly: 'Amazing, bes! Keep going!'")

print(f"👤 Your level now: {get_level_name(data['level'])}")
if correct == 5:
    print("🏆 PERFECT, BES! Precise and polished!")
    print("🐬 Dolly: 'Perfect, bes! I am so proud of you!'")
elif correct >= 3:
    print("👏 Great job, bes! Almost a Master!")
else:
    print("💪 You can do it, bes! Practice again tomorrow!")
print("=" * 50)
save_save(data)
print("Saved, bes! Come back tomorrow for your streak! 🐬🔥")
