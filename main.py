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
    choice = input("Enter your choice: ")
    if choice == "1":
        print("Start Scraping")
    elif choice =="2":
        print("Goodbye!")
    else:
        print("Invalid choice!")
def main():
    show_banner()
    show_menu()
    user_choice()
main()

