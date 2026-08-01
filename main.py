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
        return True
    elif choice =="2":
        return False
    else:
        return False

def get_search_details():
    business = input("Enter business type: ")
    location = input("Enter location: ")

    print(f"\nBusiness: {business}")
    print(f"Location: {location}")
def main():
    show_banner()
    show_menu()
    if user_choice():
        get_search_details()
main()

