from scraper import start_scraper
def show_banner():
    print("="*50)
    print("BUSINESS LEADS SCRAPER")
    print("="*50)
    print()

def show_menu():
    print("1. Start Scraping")
    print("2.Exit")
    print()

def user_choice():
    while True:
        choice = input("Enter your choice: ")
        if choice == "1":
            return True
        elif choice =="2":
            print("Goodbye!")
            return False
        else:
            print("Invalid choice.please enter 1 or 2")
            

def get_search_details():
    while True:
        business = input("Enter business type: ").strip()

        if business:
            break

        print("Business type cannot be empty.")

    while True:
        location = input("Enter location: ").strip()

        if location:
            break

        print("Location cannot be empty.")

    while True:
        try:
            target_count = int(input("Enter number of leads: "))

            if target_count > 0:
                break

            print("Please enter a number greater than 0.")

        except ValueError:
            print("Please enter a valid number.")

    start_scraper(business, location, target_count)

def main():
    show_banner()
    while True:
        show_menu()
        if user_choice():
            get_search_details()
        else:
            break
main()

