import hashlib
import time

# May catalog na,! Accession, Call No., Dewey, Subject!
books = [
    {"accession": "001", "title": "Noli Me Tangere", "author": "Jose Rizal", "call_no": "FIL 899.211 RIZ", "dewey": "899.211", "subject": "Filipino Literature", "available": True, "hiram": 2},
    {"accession": "002", "title": "El Filibusterismo", "author": "Jose Rizal", "call_no": "FIL 899.211 RIZ", "dewey": "899.211", "subject": "Filipino Literature", "available": True, "hiram": 1},
    {"accession": "003", "title": "Florante at Laura", "author": "Francisco Balagtas", "call_no": "FIL 899.211 BAL", "dewey": "899.211", "subject": "Filipino Literature", "available": False, "hiram": 3},
]
borrowed = ["Florante at Laura"]
overdue = ["Florante at Laura"]
borrowers = [
    {"name": "Juan Dela Cruz", "book": "Florante at Laura", "date": "Nov 20"},
    {"name": "Maria Santos", "book": "Noli Me Tangere", "date": "Nov 22"},
    {"name": "Jose Reyes", "book": "El Filibusterismo", "date": "Nov 25"},
]


def ask_choice(prompt, valid_options):
    # Validation: Keep asking until user gives valid input
    while True:
        choice = input(" " * 20 + prompt).strip()
        if choice in valid_options:
            return choice
        print("Invalid choice! Please enter one of:", ", ".join(valid_options))
        print("Please try again.")

def ask_centered(tanong):
    print(tanong.center(60), flush=True)
    sagot = input(" " * 20)
    return sagot.strip()

def clear_screen():
    print("\033[2J\033[H", end="", flush=True)

def press_enter():
    print("", flush=True)
    print("", flush=True)
    print("Press Enter to continue...".center(60), flush=True)
    input(" " * 20)
    clear_screen()

def loading_bar(text="LOADING..."):
    clear_screen()
    print("", flush=True)
    print("", flush=True)
    print("", flush=True)
    print("", flush=True)
    print("", flush=True)
    print(text.center(60), flush=True)
    print("", flush=True)
    for percent in range(0, 101, 10):
        bar_length = 20
        filled = int(bar_length * percent / 100)
        bar = "█" * filled + " " * (bar_length - filled)
        line = f"[{bar}] {percent}%"
        print(line.center(60), flush=True)
        time.sleep(0.20)
        if percent < 100:
            print("\033[1A", end="", flush=True)
    print("", flush=True)
    print("Loading finished!".center(60), flush=True)
    time.sleep(0.4)

# ============ HELLO - ORIGINAL, LETTER BY LETTER ============
def hello_animation():
    clear_screen()
    print("", flush=True)
    print("", flush=True)
    print("", flush=True)
    print("", flush=True)
    print("", flush=True)
    word = "HELLO!"
    for i in range(1, len(word) + 1):
        clear_screen()
        print("", flush=True)
        print("", flush=True)
        print("", flush=True)
        print("", flush=True)
        print("", flush=True)
        print(word[:i].center(60), flush=True)
        time.sleep(0.25)
    print("", flush=True)
    word2 = "WELCOME TO THE LIBRARY!"
    for i in range(1, len(word2) + 1):
        clear_screen()
        print("", flush=True)
        print("", flush=True)
        print("", flush=True)
        print("", flush=True)
        print("", flush=True)
        print("HELLO!".center(60), flush=True)
        print("", flush=True)
        print(word2[:i].center(60), flush=True)
        time.sleep(0.15)
    time.sleep(0.8)
    press_enter()

# ============ CATALOGUING! ============
def get_dewey_and_subject():
    print("", flush=True)
    print("PILI KA NG SUBJECT!".center(60), flush=True)
    print("", flush=True)
    print("1. Filipino Literature - 899.211".center(60), flush=True)
    print("2. History - 900".center(60), flush=True)
    print("3. Science - 500".center(60), flush=True)
    print("4. Math - 510".center(60), flush=True)
    print("5. English Literature - 820".center(60), flush=True)
    print("", flush=True)
    pili = input(" " * 20 + "Choose? 1-5: ").strip()
    mapping = {
        "1": ("899.211", "Filipino Literature", "FIL"),
        "2": ("900", "History", "HIS"),
        "3": ("500", "Science", "SCI"),
        "4": ("510", "Math", "MATH"),
        "5": ("820", "English Literature", "ENG"),
    }
    if pili in mapping:
        return mapping[pili]
    else:
        return ("000", "General", "GEN")

def make_call_number(dewey, prefix, author):
    apelyido = author.split()[-1].upper()[:3]
    return f"{prefix} {dewey} {apelyido}"

def catalogue_book():
    clear_screen()
    print("", flush=True)
    print("CATALOGUING!".center(60), flush=True)
    print("=================".center(60), flush=True)
    print("", flush=True)
    title = ask_centered("Title,?")
    print("", flush=True)
    author = ask_centered("Author,?")
    print("", flush=True)
    dewey, subject, prefix = get_dewey_and_subject()
    accession = f"{len(books) + 1:03d}"
    call_no = make_call_number(dewey, prefix, author)
    print("", flush=True)
    print("CATALOG CARD!".center(60), flush=True)
    print("----------------".center(60), flush=True)
    print(f"Accession No.: {accession}".center(60), flush=True)
    print(f"Title: {title}".center(60), flush=True)
    print(f"Author: {author}".center(60), flush=True)
    print(f"Call No.: {call_no}".center(60), flush=True)
    print(f"Dewey: {dewey}".center(60), flush=True)
    print(f"Subject: {subject}".center(60), flush=True)
    print("", flush=True)
    books.append({
        "accession": accession, "title": title, "author": author,
        "call_no": call_no, "dewey": dewey, "subject": subject,
        "available": True, "hiram": 0
    })
    print("Na-catalogue na,!".center(60), flush=True)
    press_enter()

# ============ REAL-TIME FILTER - DALAWA, BY BOOK AT BY BORROWER ============
def filtered():
    clear_screen()
    print("SEARCH BY BOOK - REAL TIME FILTER".center(60), flush=True)
    print("As you type, it filters in real time!".center(60), flush=True)
    keyword = ask_centered("What are you searching for? ").lower()
    while True:
        clear_screen()
        print("FILTERED RESULT".center(60), flush=True)
        print("".center(60), flush=True)
        filtered_books = [b for b in books if keyword in b["title"].lower() or keyword in b["author"].lower() or keyword in b["call_no"].lower() or keyword in b["subject"].lower()]
        if not filtered_books:
            print("No results found! No book matches that keyword.".center(60), flush=True)
            break
        else:
            for i, b in enumerate(filtered_books, 1):
                status = "Available" if b["available"] else "BORROWED"
                print(f"{i}. {b['title']}".center(60), flush=True)
                print(f"   Author: {b.get('author', 'N/A')}".center(60), flush=True)
                print(f"   Call No: {b.get('call_no', 'N/A')} | Subject: {b.get('subject', 'N/A')}".center(60), flush=True)
                print(f"   Status: {status}".center(60), flush=True)
                if not b["available"]:
                    print(f"   Borrower: {b.get('borrower', 'N/A')} | Due: {b.get('due_date', 'N/A')}".center(60), flush=True)
                print("   --------------------".center(60), flush=True)
            print("".center(60), flush=True)
            print("--- SUB-MENU (while filtered!) ---".center(60), flush=True)
            print("1. Borrow this book".center(60), flush=True)
            print("2. Return this book".center(60), flush=True)
            print("3. Search Again".center(60), flush=True)
            print("4. Back to Main Menu".center(60), flush=True)
            sub = ask_centered("What would you like to do? 1-4: ")
            if sub == "1":
                try:
                    print("".center(60), flush=True)
                    print("--- LIST OF BOOKS (Same as Menu #5) ---".center(60), flush=True)
                    for i, b in enumerate(filtered_books, 1):
                        status2 = "Available" if b["available"] else "Borrowed"
                        print(f"{i}. {b['title']}".center(60), flush=True)
                        print(f"   Author: {b.get('author', 'N/A')}".center(60), flush=True)
                        print(f"   Call No: {b.get('call_no', 'N/A')} | Subject: {b.get('subject', 'N/A')}".center(60), flush=True)
                        print(f"   Status: {status2}".center(60), flush=True)
                        if not b["available"]:
                            print(f"   Borrower: {b.get('borrower', 'N/A')} | Due: {b.get('due_date', 'N/A')}".center(60), flush=True)
                        print("   --------------------".center(60), flush=True)
                    print("".center(60), flush=True)
                    num = int(ask_centered("Which number would you like to borrow? "))
                    book = filtered_books[num-1]
                    if book["available"]:
                        book["available"] = False
                        borrowed.append(book["title"])
                        print(f"AYAN! {book['title']} - BORROWED NA!".center(60), flush=True)
                    else:
                        print("This book is already borrowed!".center(60), flush=True)
                    press_enter()
                except:
                    print("Mali yung number,!".center(60), flush=True)
                    press_enter()
            elif sub == "2":
                try:
                    num = int(ask_centered("Which number would you like to return? "))
                    book = filtered_books[num-1]
                    if not book["available"]:
                        book["available"] = True
                        if book["title"] in borrowed:
                            borrowed.remove(book["title"])
                        print(f"AYAN! {book['title']} - AVAILABLE NA ULIT!".center(60), flush=True)
                    else:
                        print("Nasa AVAILABLE na yan,!".center(60), flush=True)
                    press_enter()
                except:
                    print("Mali yung number,!".center(60), flush=True)
                    press_enter()
            elif sub == "3":
                keyword = ask_centered("Bagong search,? ").lower()
            elif sub == "4":
                break
            else:
                print("1 hanggang 4 lang,!".center(60), flush=True)
                press_enter()

# ============ SEARCH BY BORROWER - SIYA! IBINALIK NA! ============
def search_by_borrower():
    clear_screen()
    print("SEARCH BY BORROWER - SIYA!".center(60), flush=True)
    print("Hanapin mo kung sino humiram!".center(60), flush=True)
    print("", flush=True)
    keyword = ask_centered("Sinong hahanapin mo,? ").lower()
    found = [x for x in borrowers if keyword in x["name"].lower() or keyword in x["book"].lower()]
    print("", flush=True)
    if not found:
        print("No record! This book was not borrowed!".center(60), flush=True)
    else:
        print("FILTERED RESULT".center(60), flush=True)
        print("", flush=True)
        for x in found:
            print(f"{x['name']} - {x['book']} - {x['date']}".center(60), flush=True)
    press_enter()


def load_admins():
    try:
        with open("storage/admins.json") as f:
            return json.load(f)
    except:
        return [{"username": "librarian", "password": "03ac674216f3e15c761ee1a5e255f067953623c8b388b4459e13f978d7c846f4"}]

def save_admins(admins):
    with open("storage/admins.json", "w") as f:
        json.dump(admins, f, indent=2)

def add_admin():
    print("--- ADD NEW ADMIN ---".center(60))
    new_user = ask_centered("New Username: ")
    new_pass = ask_centered("New Password: ")
    admins = load_admins()
    print(f"DEBUG username=[{username}] password=[{password}]")
    print(f"DEBUG hash=[{hashlib.sha256(password.encode()).hexdigest()}]")
    print(f"DEBUG admins={admins}")
    print(f"DEBUG username=[{username}] password=[{password}]")
    print(f"DEBUG hash=[{hashlib.sha256(password.encode()).hexdigest()}]")
    print(f"DEBUG admins={admins}")
    # Pansalo: Bawal duplicate!
    for a in admins:
        if a["username"] == new_user:
            print("Username already exists! Please try another.".center(60))
            return
    admins.append({"username": new_user, "password": hashlib.sha256(new_pass.strip().encode()).hexdigest()})
    save_admins(admins)
    print(f"Admin '{new_user}' added successfully!".center(60))
    print("You can now login with this account.".center(60))

def dancing_login():
    clear_screen()
    print("LIBRARY".center(60))
    print("[WELCOME - ANIMATION LANG TO]".center(60))
    print("".center(60))
    print("Mag-login ka sa baba, bes.".center(60))
    time.sleep(1.0)
    for try_num in range(1, 4):
        print(f"TRY {try_num} / 3".center(60))
        username = ask_centered("Username: ").strip()
        password = ask_centered("Password,?").strip()
        password_hash = hashlib.sha256(password.encode()).hexdigest()
        stored_hash = "03ac674216f3e15c761ee1a5e255f067953623c8b388b4459e13f978d7c846f4"
        if username.lower() == "librarian" and password_hash == stored_hash:
            print("Login successful. Welcome, Librarian.".center(60))
            press_enter()
            return True
        else:
            print("Oops! Wrong! Please try again!".center(60))
            print(f"You have {3 - try_num} tries left!".center(60))
            if try_num == 3:
                print("You have run out of tries!".center(60))
                return False
    return False
    return False

def goodbye_animation():
    clear_screen()
    print("", flush=True)
    print("", flush=True)
    print("", flush=True)
    print("", flush=True)
    print("", flush=True)
    word = "Thank you. Goodbye."
    for i in range(len(word), -1, -1):
        clear_screen()
        print("", flush=True)
        print("", flush=True)
        print("", flush=True)
        print("", flush=True)
        print("", flush=True)
        print(word[:i].center(60), flush=True)
        time.sleep(0.25)
    print("", flush=True)
    word2 = "SALAMAT SA PAGBISITA!"
    for i in range(len(word2), -1, -1):
        clear_screen()
        print("", flush=True)
        print("", flush=True)
        print("", flush=True)
        print("", flush=True)
        print("", flush=True)
        print(word2[:i].center(60), flush=True)
        time.sleep(0.15)
    time.sleep(0.8)
    press_enter()
    clear_screen()
    print("", flush=True)
    print("", flush=True)
    print("", flush=True)
    print("End of Program.".center(60), flush=True)

def main_program():
    while True:
        clear_screen()
        print("--- LIBRARIAN MENU ---".center(60))
        print("".center(60))
        print("1. Check a Book")
        print("2. Borrow a Book")
        print("3. Return a Book")
        print("4. Add a Book")
        print("5. View All Books")
        print("6. Edit a Book")
        print("7. Delete a Book")
        print("8. View Overdue Books Only")
        print("9. Data Mining Report")
        print("10. Add Admin")
        print("11. Logout")
        print("12. Exit")
        print("", flush=True)
        print("", flush=True)
        choice = input("What would you like to do? Enter 1 to 12: ").strip()

        #! WALANG LOADING BAR SA EXIT! DIRETSO GOODBYE NA!
        if choice == "12":
            goodbye_animation()
            return "exit"
        if choice == "11":
            print("Logging out... Balik sa login, bes!".center(60))
            return "logout"

        loading_texts = {
            "1": "LOADING CHECK...",
            "2": "LOADING BORROW...",
            "3": "LOADING RETURN...",
            "4": "LOADING CATALOGING...",
            "5": "LOADING ALL BOOKS...",
            "6": "LOADING EDIT...",
            "7": "LOADING DELETE...",
            "8": "LOADING OVERDUE...",
            "9": "LOADING DATA MINING...",
            "10": "LOADING ADD ADMIN...",
            "11": "LOGGING OUT...",
        }
        if choice in loading_texts:
            loading_bar(loading_texts[choice])
        else:
            print("", flush=True)
            print("1 hanggang 12 lang,!".center(60), flush=True)
            press_enter()
            continue

        if choice == "10":
            add_admin()
            continue
        if choice == "1":
            clear_screen()
            print("CHECK!".center(60), flush=True)
            print("1. Search by Book".center(60), flush=True)
            print("2. Search by Borrower".center(60), flush=True)
            pili = ask_choice("Choose? 1 or 2? ", ["1", "2"])
            if pili == "2":
                search_by_borrower()
            else:
                filtered()
            press_enter()
        elif choice == "2":
            clear_screen()
            print("", flush=True)
            print("MANGHIRAM NG LIBRO".center(60), flush=True)
            print("", flush=True)
            for i, b in enumerate(books, 1):
                status = "Available" if b["available"] else "Borrowed"
                print(f"{i}. [{b['accession']}] {b['title']} [{b['call_no']}] [{status}]".center(60), flush=True)
            print("", flush=True)
            try:
                num = int(ask_centered("Which number?"))
                if 1 <= num <= len(books) and books[num-1]["available"]:
                    books[num-1]["available"] = False
                    books[num-1]["hiram"] += 1
                    borrowed.append(books[num-1]["title"])
                    pangalan = ask_centered("Pangalan mo,?")
                    borrowers.append({"name": pangalan, "book": books[num-1]["title"], "date": "Ngayon"})
                    print("", flush=True)
                    print("You have borrowed it! Please return it on time!".center(60), flush=True)
                else:
                    print("", flush=True)
                    print("Borrowed na yan,!".center(60), flush=True)
            except:
                print("Number lang,!".center(60), flush=True)
            press_enter()
        elif choice == "3":
            clear_screen()
            print("", flush=True)
            print("MAGBALIK NG LIBRO".center(60), flush=True)
            print("", flush=True)
            if not borrowed:
                print("You have not borrowed any books!".center(60), flush=True)
            else:
                for i, t in enumerate(borrowed, 1):
                    print(f"{i}. {t}".center(60), flush=True)
                print("", flush=True)
                try:
                    num = int(ask_centered("Which number would you like to return?"))
                    title = borrowed.pop(num-1)
                    for b in books:
                        if b["title"] == title:
                            b["available"] = True
                    if title in overdue:
                        overdue.remove(title)
                    print("", flush=True)
                    print("Naibalik na,! Salamat!".center(60), flush=True)
                except:
                    print("Mali,!".center(60), flush=True)
            press_enter()
        elif choice == "4":
            catalogue_book()
        elif choice == "5":
            clear_screen()
            print("", flush=True)
            print("LAHAT NG LIBRO - MAY CATALOG NA!".center(60), flush=True)
            print("", flush=True)
            for b in books:
                status = "Available" if b["available"] else "Borrowed"
                print(f"[{b['accession']}] {b['title']} - {b['author']}".center(60), flush=True)
                print(f"Call No.: {b['call_no']} | {b['subject']} | Dewey: {b['dewey']} [{status}]".center(60), flush=True)
                print("", flush=True)
            press_enter()
        elif choice == "6":
            clear_screen()
            print("", flush=True)
            print("MAG-EDIT NG LIBRO".center(60), flush=True)
            print("", flush=True)
            for i, b in enumerate(books, 1):
                print(f"{i}. [{b['accession']}] {b['title']} [{b['call_no']}]".center(60), flush=True)
            print("", flush=True)
            try:
                num = int(ask_centered("Which number?"))
                new_title = ask_centered("Bagong title,?")
                books[num-1]["title"] = new_title
                print("", flush=True)
                print("Na-edit na,!".center(60), flush=True)
            except:
                print("Mali,!".center(60), flush=True)
            press_enter()
        elif choice == "7":
            clear_screen()
            print("", flush=True)
            print("MAG-DELETE NG LIBRO".center(60), flush=True)
            print("", flush=True)
            for i, b in enumerate(books, 1):
                print(f"{i}. [{b['accession']}] {b['title']} [{b['call_no']}]".center(60), flush=True)
            print("", flush=True)
            try:
                num = int(ask_centered("Which number would you like to delete?"))
                alis = books.pop(num-1)
                print("", flush=True)
                print(f"Binura mo si {alis['title']},!".center(60), flush=True)
            except:
                print("Mali,!".center(60), flush=True)
            press_enter()
        elif choice == "8":
            clear_screen()
            print("", flush=True)
            print("OVERDUE LANG!".center(60), flush=True)
            print("", flush=True)
            if not overdue:
                print("No overdue books! Very good!".center(60), flush=True)
            else:
                for t in overdue:
                    for b in books:
                        if b["title"] == t:
                            print(f"- {t} [{b['call_no']}] - OVERDUE! Return it now,!".center(60), flush=True)
            press_enter()
        elif choice == "9":
            clear_screen()
            print("", flush=True)
            print("DATA MINING REPORT".center(60), flush=True)
            print("=================".center(60), flush=True)
            print("", flush=True)
            print(f"Total ng libro: {len(books)}".center(60), flush=True)
            print(f"Total ng hiniram: {len(borrowed)}".center(60), flush=True)
            print(f"Total ng overdue: {len(overdue)}".center(60), flush=True)
            print(f"Total ng borrowers: {len(borrowers)}".center(60), flush=True)
            print("", flush=True)
            subjects = {}
            for b in books:
                subjects[b["subject"]] = subjects.get(b["subject"], 0) + 1
            for subj, count in subjects.items():
                print(f"{subj}: {count} libro".center(60), flush=True)
            print("", flush=True)
            if books:
                pinaka = max(books, key=lambda x: x["hiram"])
                print(f"Pinaka-hiniram: {pinaka['title']} ({pinaka['hiram']}x)".center(60), flush=True)
            print("", flush=True)
            print("Ikaw ang nag-data mining,!".center(60), flush=True)
            press_enter()

hello_animation()
while True:
        if dancing_login():
            result = main_program()
            if result == "logout":
                print("Logged out! Balik sa login, bes!")
                continue
            else:
                break
        else:
            break
