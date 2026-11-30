def main():
    try:
        storage_mb = float(input("Enter storage used in MB: "))
        if storage_mb < 0:
            print("Storage cannot be negative.")
            return
    except ValueError:
        print("Please enter a valid number.")
        return

    print(f"Estimated storage: {storage_mb:,.2f} MB")


if __name__ == "__main__":
    main()
