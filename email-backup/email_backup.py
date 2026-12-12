import smtplib, ssl, getpass, os, re, glob
from email.message import EmailMessage

def ask_email(prompt, allow_empty=False, default=""):
    while True:
        email = input(prompt).strip()
        if allow_empty and email == "":
            return default
        if re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email):
            return email
        print("Mukhang hindi email yan, bes. Try mo ulit!")

def parse_selection(choice, files):
    choice = choice.strip().lower()
    if choice == "all":
        return files
    selected = []
    for part in choice.split(","):
        part = part.strip()
        if "-" in part:
            try:
                s, e = part.split("-", 1)
                for n in range(int(s), int(e)+1):
                    if 1 <= n <= len(files):
                        selected.append(files[n-1])
            except:
                pass
        elif part.isdigit():
            n = int(part)
            if 1 <= n <= len(files):
                selected.append(files[n-1])
    return list(dict.fromkeys(selected))

def main():
    print("--- EMAIL BACKUP TOOL - V4 ---")
    print("")
    my_email = ask_email("Your Gmail: ")
    to_email = ask_email("Send to (Enter lang kung same): ", allow_empty=True, default=my_email)
    print("")
    print("Anong files yung isesend natin, bes?")
    print("--- Available files ---")
    files = sorted(glob.glob("*.py") + glob.glob("*.json") + glob.glob("*.txt"))
    for i, f in enumerate(files, 1):
        print(f"{i}. {f} ({os.path.getsize(f)} bytes)")
    print("-----------------------")
    print("Tips, bes: 46 lang = isa, 41,42,44 = pili, 41-43 = range, all = lahat!")
    choice = input("Pili ka ng numbers, bes: ").strip()
    selected = parse_selection(choice, files)
    if not selected:
        print("Wala kang napili, bes!")
        return
    print("")
    print("Isesend natin, bes:")
    for f in selected:
        print(f" - {f}")
    print("")
    auto_subject = f"Backup - {', '.join(selected)} - {len(selected)} files"
    if len(auto_subject) > 70:
        auto_subject = f"Backup - {len(selected)} files - {selected[0]} at iba pa"
    print(f"Suggested subject, bes: {auto_subject}")
    subject = input("Subject (Enter = gamitin yung suggested, bes): ").strip()
    if subject == "":
        subject = auto_subject
    auto_msg = f"Bes, eto yung backup ko - {', '.join(selected)}. {len(selected)} files, naka-attach na lahat!"
    print(f"Suggested message, bes: {auto_msg}")
    message = input("Message (Enter = gamitin yung suggested, bes): ").strip()
    if message == "":
        message = auto_msg
    confirm = input(f"Tuloy, bes? Subject: [{subject}] (y/n): ").strip().lower()
    if confirm != "y":
        print("Cancel, bes!")
        return
    app_pass = getpass.getpass("App Password (16 letters, hidden): ").replace(" ", "").strip()
    if len(app_pass) != 16:
        print(f"Bes, {len(app_pass)} letters lang yan! Dapat 16!")
        return
    msg = EmailMessage()
    msg["From"] = my_email
    msg["To"] = to_email
    msg["Subject"] = subject
    msg.set_content(message)
    for filename in selected:
        with open(filename, "rb") as f:
            msg.add_attachment(f.read(), maintype="text", subtype="plain", filename=filename)
        print(f"Na-attach ko na si {filename}, bes!")
    try:
        context = ssl.create_default_context()
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.ehlo()
            server.starttls(context=context)
            server.ehlo()
            server.login(my_email, app_pass)
            server.send_message(msg)
        print(f"NASEND NA, BES! {len(selected)} files! Subject: {subject}")
    except Exception as e:
        print(f"Ayaw pa rin, bes: {e}")

if __name__ == "__main__":
    main()
