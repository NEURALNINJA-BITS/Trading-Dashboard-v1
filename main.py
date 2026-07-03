WATCHLIST_FILE = "watchlist.txt"

watchlist = []


def display_header():
    print("=" * 40)
    print("       TRADING DASHBOARD")
    print("=" * 40)


def display_menu():
    print("\n1. Add Stock")
    print("2. Remove Stock")
    print("3. View Watchlist")
    print("4. Save Watchlist")
    print("5. Load Watchlist")
    print("6. Exit")


def get_choice():
    while True:
        try:
            choice = int(input("\nEnter your choice: "))

            if 1 <= choice <= 6:
                return choice
            else:
                print("Please enter a number between 1 and 6.")

        except ValueError:
            print("Please enter a valid integer.")


def add_stock():
    stock_symbol = input("Enter Stock Symbol: ").upper().strip()
    company_name = input("Enter Company Name: ").strip()

    if stock_symbol in watchlist:
        print(f"{stock_symbol} already exists in your watchlist.")
        return

    watchlist.append(stock_symbol)

    print(f"{stock_symbol} ({company_name}) added successfully.")


def remove_stock():
    stock_symbol = input("Enter Stock Symbol to remove: ").upper().strip()

    if stock_symbol in watchlist:
        watchlist.remove(stock_symbol)
        print(f"{stock_symbol} removed successfully.")

    else:
        print("Stock not found in watchlist.")


def view_watchlist():

    if len(watchlist) == 0:
        print("\nYour watchlist is empty.")
        return

    print("\n========== WATCHLIST ==========")

    for index, stock in enumerate(watchlist, start=1):
        print(f"{index}. {stock}")

    print("===============================")


def save_watchlist():

    with open(WATCHLIST_FILE, "w") as file:

        for stock in watchlist:
            file.write(stock + "\n")

    print(f"\n{len(watchlist)} stock(s) saved successfully.")


def load_watchlist():

    try:

        watchlist.clear()

        with open(WATCHLIST_FILE, "r") as file:

            for line in file:
                stock = line.strip()

                if stock != "":
                    watchlist.append(stock)

        print(f"\n{len(watchlist)} stock(s) loaded successfully.")

    except FileNotFoundError:
        print("\nNo saved watchlist found.")


def main():

    display_header()

    while True:

        display_menu()

        choice = get_choice()

        if choice == 1:
            add_stock()

        elif choice == 2:
            remove_stock()

        elif choice == 3:
            view_watchlist()

        elif choice == 4:
            save_watchlist()

        elif choice == 5:
            load_watchlist()

        elif choice == 6:
            print("\nThank you for using Trading Dashboard.")
            break


if __name__ == "__main__":
    main()