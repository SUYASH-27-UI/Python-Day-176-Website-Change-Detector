import requests
import hashlib
import json
import os

DATA_FILE = "website_data.json"


def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            return json.load(file)

    return {}


def save_data(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)


def check_website(url):
    try:
        response = requests.get(
            url,
            timeout=15,
            headers={"User-Agent": "WebsiteChangeMonitor/1.0"}
        )

        response.raise_for_status()

        content_hash = hashlib.sha256(
            response.text.encode("utf-8")
        ).hexdigest()

        data = load_data()

        if url not in data:
            data[url] = content_hash
            save_data(data)

            print("Website saved successfully!")
            print("Future checks will detect content changes.")

        elif data[url] == content_hash:
            print("No changes detected.")

        else:
            print("Website content has changed!")

            data[url] = content_hash
            save_data(data)

            print("New website version saved.")

    except requests.RequestException as error:
        print("Website checking failed:", error)


while True:
    print("\n===== WEBSITE CHANGE DETECTOR =====")
    print("1. Check Website")
    print("2. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        url = input("Enter website URL: ").strip()

        if not url.startswith(("http://", "https://")):
            print("Please enter a valid HTTP or HTTPS URL.")
        else:
            check_website(url)

    elif choice == "2":
        print("Monitor closed.")
        break

    else:
        print("Invalid choice!")
