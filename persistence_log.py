#diccionary
DATABASE_FILE = "database.txt"


#  ADD A BLOCKER "Append Mode"
def add_blocker():
    blocker = input("Enter your Daily Blocker: ").strip()

    if blocker == "":
        print("No input detected. Blocker was NOT saved.")
        return

    with open(DATABASE_FILE, "a", encoding="utf-8") as file:
        file.write(blocker + "\n")

    print("Blocker saved successfully to database.txt.")


# FETCH ALL BLOCKERS (Read mode)
def fetch_blockers():
    try:
        with open(DATABASE_FILE, "r", encoding="utf-8") as file:
            lines = file.readlines()
    except FileNotFoundError:
        print("ERROR: database.txt was not found.")
        print("Please add at least one blocker before fetching records.")
        return

    if len(lines) == 0:
        print("The database is empty. No blockers have been logged yet.")
        return
    print("TEAM DAILY STATUS - All Blockers")
  

    for i in range(len(lines)):
        print(str(i + 1) + ". " + lines[i].strip())
    print("Total records: " + str(len(lines)))
   


#  OVERWRITE WITH WARNING (Write mode)
def overwrite_database():
    try:
        with open(DATABASE_FILE, "r", encoding="utf-8") as file:
            pass
        print("WARNING: You are about to OVERWRITE database.txt.")
        print("This will permanently delete ALL existing records.")
        confirm = input("Type YES to confirm, or anything else to cancel: ").strip()

        if confirm != "YES":
            print("Overwrite cancelled. Your data is safe.")
            return

    except FileNotFoundError:
        print("No existing file found. A new database.txt will be created.")

    new_entry = input("Enter the first blocker for the new database: ").strip()

    with open(DATABASE_FILE, "w", encoding="utf-8") as file:
        file.write(new_entry + "\n")

    print("Database has been overwritten with the new entry.")


# MAIN MENU
def show_menu():
    print("TEAM DAILY STATUS - Persistence Log")
    print("1. Log a new Daily Blocker  (Append)")
    print("2. Fetch all Blockers       (Read)")
    print("3. Overwrite the database   (Write)")
    print("4. Exit")
   


def run_option(choice):
    if choice == "1":
        add_blocker()
    elif choice == "2":
        fetch_blockers()
    elif choice == "3":
        overwrite_database()
    elif choice == "4":
        print("Goodbye! Your data has been saved to database.txt.")
    else:
        print("Invalid option. Please enter a number between 1 and 4.")


def main():
    show_menu()
    choice = input("Select an option (1-4): ").strip()
    run_option(choice)


main()


# =============================================================
#  STEP 5 - ENGLISH PRACTICE
# =============================================================
#
# -- PROTOCOL SELECTION (3-C Rule: Clear, Concise, Courteous) --
#
# 1. I will reach out to the team via Slack because a file error
#    is an immediate blocker that requires a fast response from
#    whoever has access to the server environment.
#
# 2. I would send a follow-up email to the project lead if the
#    issue is not1
#  resolved within the hour, since email provides
#    a documented record of the incident for future reference.
#
# 3. I will open a Jira ticket to formally track the bug,
#    ensuring the engineering team can assign, prioritize, and
#    monitor the fix through our standard workflow.
#
#
# -- VOCABULARY INTEGRATION --
#
# This script is built around the idea of Persistence: every
# blocker a team member logs is written to a text file, so the
# data survives after the program closes. When a user selects
# the Fetch option, the program reads all stored records and
# displays them in a numbered list. To protect that data, the
# script warns the user before any Overwrite takes place, and
# requires a typed confirmation before replacing the file
# contents. If a technical problem occurs, the best action is
# to Reach out to the team lead through Slack right away, so
# the issue can be resolved before it blocks the rest of the
# team.
#
# =============================================================