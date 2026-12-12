import os
import shutil
import time
import hashlib
import sys
from datetime import datetime

print("=== FILE LINIS NI BES - V3.2 HYBRID ===")

def typewriter(text):
    for letter in text:
        print(letter, end="", flush=True)
        time.sleep(0.03)
    print()

def tanong_oo_hindi(tanong):
    while True:
        sagot = input(tanong).lower().strip()
        if sagot == "oo":
            return True
        elif sagot == "hindi":
            return False
        else:
            print("Ay, bes, oo o hindi lang!")

def kuha_hash(path):
    try:
        h = hashlib.md5()
        with open(path, "rb") as f:
            chunk = f.read(8192)
            while chunk:
                h.update(chunk)
                chunk = f.read(8192)
        return h.hexdigest()
    except:
        return None

def gawa_unique_name_v3_1(original_file, folder_target):
    base, ext = os.path.splitext(original_file)
    if " (" in base and base.endswith(")"):
        try:
            base = base.rsplit(" (", 1)[0]
        except:
            pass
    ngayon = datetime.now().strftime("%Y-%m-%d_%I-%M-%S%p")
    bagong_name = f"{base}_{ngayon}{ext}"
    bagong_path = os.path.join(folder_target, bagong_name)
    while os.path.exists(bagong_path):
        time.sleep(1)
        ngayon = datetime.now().strftime("%Y-%m-%d_%I-%M-%S%p")
        bagong_name = f"{base}_{ngayon}{ext}"
        bagong_path = os.path.join(folder_target, bagong_name)
    return bagong_name, bagong_path

def lipat_na_may_unique_check(lumang_path, target_folder, original_name):
    normal_path = os.path.join(target_folder, original_name)
    if not os.path.exists(normal_path):
        shutil.move(lumang_path, normal_path)
        return original_name, False
    else:
        bagong_name, bagong_path = gawa_unique_name_v3_1(original_name, target_folder)
        shutil.move(lumang_path, bagong_path)
        return bagong_name, True

# --- BAGO, BES! SEARCH ALL GAYA SA WINDOWS '*'! ---
def hanapin_email_backup():
    """
    Hanapin si email_backup.py kahit nangapit-bahay siya, bes!
    Gaya sa Windows na '*' - hahalungkatin lahat!
    """
    target = "email_backup.py"
    # 1. Katabi lang ba? Pinaka-mabilis, bes!
    if os.path.exists(target):
        print("Ayun, bes! Katabi lang pala!")
        return os.getcwd()
    # 2. Nangapit-bahay? Hahalungkatin natin!
    print("Wala siya sa tabi, bes! Hahanapin ko sa kapitbahay...")
    # Saan tayo maghahanap? Sa home at sa current folder, bes!
    # Huwag sa buong /storage, bes - ang tagal nun! Sa home lang!
    start_dirs = [os.getcwd(), os.path.expanduser("~")]
    # Iwasan yung paulit-ulit, bes!
    seen = set()
    for start in start_dirs:
        for root, dirs, files in os.walk(start):
            # Skip yung mga mabibigat na folders, bes! Para hindi mag-hang!
            # Tulad ng .git, __pycache__, node_modules
            dirs[:] = [d for d in dirs if d not in (".git", "__pycache__", "node_modules", ".cache")]
            if target in files:
                found = os.path.join(root, target)
                print(f"Nakita ko na, bes! Nandito siya: {found}")
                return root
            # Para hindi tayo lumalim ng sobra, bes! 3 levels lang!
            # Hal: /home/user/a/b/c - pag lumampas na, skip!
            depth = root.count(os.sep) - start.count(os.sep)
            if depth > 3:
                dirs[:] = []
    return None

def linisin():
    typewriter("Hello, Bes!")
    typewriter("V3.2 Hybrid na tayo! Linis + Email Backup!")
    print("")
    print("Saan yung makalat, bes?")
    print("1. Download")
    print("2. DCIM")
    print("3. I-type ko yung folder ko")
    pili = input("Pili ka, bes? 1, 2, o 3? ").strip()
    if pili == "1":
        folder = "/storage/emulated/0/Download"
    elif pili == "2":
        folder = "/storage/emulated/0/DCIM"
    elif pili == "3":
        folder = input("Anong folder? ").strip()
    else:
        folder = "/storage/emulated/0/Download"
    if not os.path.exists(folder):
        print(f"Ay, bes! Walang ganyang folder: {folder}")
        return
    print("")
    by_date = tanong_oo_hindi("By date din yung folder? Oo o Hindi? ")
    print("")
    categories = {
        "Pictures": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".heic"],
        "Videos": [".mp4", ".mov", ".mkv", ".avi"],
        "Documents": [".pdf", ".txt", ".docx", ".doc", ".xlsx", ".pptx"],
        "Music": [".mp3", ".wav", ".m4a"],
        "Code": [".py", ".html", ".css", ".js", ".json"],
        "Archives": [".zip", ".rar"]
    }
    files = [f for f in os.listdir(folder) if os.path.isfile(os.path.join(folder, f))]
    if len(files) == 0:
        print("Ay, bes! Malinis na siya!")
        return
    print(f"May {len(files)} na file dito, bes!")
    for f in files:
        print(f" - {f}")
    print("")
    print("Chine-check ko yung duplicate, bes...")
    nakita_hash = {}
    duplicates = []
    hindi_duplicate = []
    for f in files:
        path = os.path.join(folder, f)
        h = kuha_hash(path)
        if h and h in nakita_hash:
            duplicates.append(f)
            print(f"Duplicate: {f} - pareho ni {nakita_hash[h]}")
        else:
            if h:
                nakita_hash[h] = f
            hindi_duplicate.append(f)
    if len(duplicates) == 0:
        print("Walang duplicate, bes! Good!")
    else:
        print(f"May {len(duplicates)} na duplicate, bes!")
    print("")
    gusto = tanong_oo_hindi("Lilinisin ko na ba, bes? Oo o Hindi? ")
    if not gusto:
        print("Sige, bes! Hindi ko ginalaw!")
        return
    nalipat = 0
    na_rename = 0
    na_dup = 0
    if len(duplicates) > 0:
        dup_folder = os.path.join(folder, "Duplicates")
        if not os.path.exists(dup_folder):
            os.makedirs(dup_folder)
        for f in duplicates:
            bagong_name, ni_rename = lipat_na_may_unique_check(os.path.join(folder, f), dup_folder, f)
            if ni_rename:
                print(f"Duplicate -> Duplicates/{bagong_name} [ni-rename kasi may kapangalan]")
                na_rename += 1
            else:
                print(f"Duplicate -> Duplicates/{bagong_name}")
            na_dup += 1
    for f in hindi_duplicate:
        _, ext = os.path.splitext(f)
        ext = ext.lower()
        cat = "Others"
        for c, exts in categories.items():
            if ext in exts:
                cat = c
                break
        target = os.path.join(folder, cat)
        if by_date:
            mtime = os.path.getmtime(os.path.join(folder, f))
            date_str = datetime.fromtimestamp(mtime).strftime("%Y-%m")
            target = os.path.join(target, date_str)
        if not os.path.exists(target):
            os.makedirs(target)
        bagong_name, ni_rename = lipat_na_may_unique_check(os.path.join(folder, f), target, f)
        if ni_rename:
            print(f"Nalipat ko na si {f} -> {os.path.relpath(target, folder)}/{bagong_name} [ni-rename kasi may kapangalan]")
            na_rename += 1
        else:
            print(f"Nalipat ko na si {f} -> {os.path.relpath(target, folder)}/{bagong_name}")
        nalipat += 1
        time.sleep(1)
    print("")
    typewriter(f"Yehey! Nalipat ko na {nalipat} na files!")
    if na_dup > 0:
        typewriter(f"At {na_dup} na duplicate, nilagay ko sa Duplicates/!")
    if na_rename > 0:
        typewriter(f"At {na_rename} lang yung ni-rename ko ng file_date_time, yung may kapangalan lang!")
    else:
        typewriter("Walang ni-rename, bes! Lahat original name lang kasi walang kapangalan!")
    typewriter("Malinis na! Ikaw ang nag-linis, bes!")

while True:
    print("")
    print("Ano gusto mo, bes?")
    print("1. Linisin yung makalat")
    print("2. Email Backup")
    print("3. Exit")
    choice = input("Pili ka, bes? 1, 2, o 3? [Enter = 1 Linis lang] ").strip()
    if choice == "":
        choice = "1"
    if choice == "1":
        linisin()
    elif choice == "2":
        print("")
        print("Tatawagin ko na si Email Backup, bes!")
        try:
            folder_ng_email = hanapin_email_backup()
            if folder_ng_email is None:
                print("Ay, bes! Hindi ko talaga siya makita kahit nangapit-bahay na ako!")
            else:
                if folder_ng_email not in sys.path:
                    sys.path.append(folder_ng_email)
                import email_backup
                email_backup.main()
        except Exception as e:
            print(f"Ay, bes! Nag-error si Email Backup: {e}")
    elif choice == "3":
        typewriter("Bye, bes! Malinis na tayo!")
        break
    else:
        print("Ay, bes! 1, 2, o 3 lang!")
