import csv
import json
import requests


def fetch_world_bank_data(url, json_filename):
    try:
        response = requests.get(url, timeout=15)
        if response.status_code != 200:
            print(f"Помилка HTTP-запиту. Код відповіді сервера: {response.status_code}")
            return None

        data = response.json()

        with open(json_filename, "w", encoding="utf-8") as json_file:
            json.dump(data, json_file, ensure_ascii=False, indent=4)

        return data
    except requests.exceptions.RequestException as e:
        print(f"Помилка під час виконання запиту до API: {e}")
    except (OSError, IOError) as e:
        print(f"Помилка запису JSON-файлу: {e}")
    except json.JSONDecodeError as e:
        print(f"Помилка декодування JSON-відповіді: {e}")
    return None


def convert_json_to_csv(json_data, csv_filename):
    if not json_data or len(json_data) < 2 or not json_data[1]:
        print("Недостатньо даних у відповіді API для перетворення у CSV.")
        return False

    records = json_data[1]
    filtered_rows = []

    for item in records:
        value = item.get("value")
        filtered_rows.append({
            "Country Name": item.get("country", {}).get("value", ""),
            "Country Code": item.get("countryiso3code", ""),
            "Indicator Name": item.get("indicator", {}).get("value", ""),
            "Year": item.get("date", ""),
            "Value": round(value, 3) if value is not None else ""
        })

    filtered_rows.sort(key=lambda row: (row["Country Code"], row["Year"]))

    fieldnames = ["Country Name", "Country Code", "Indicator Name", "Year", "Value"]

    try:
        with open(csv_filename, "w", encoding="utf-8", newline="") as csv_file:
            writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(filtered_rows)
        return True
    except (OSError, IOError) as e:
        print(f"Помилка запису CSV-файлу: {e}")
        return False


def display_file_content(filename, title):
    print(f"\n{'=' * 60}")
    print(title)
    print(f"{'=' * 60}")
    try:
        with open(filename, "r", encoding="utf-8") as file:
            print(file.read())
    except FileNotFoundError:
        print(f"Файл '{filename}' не знайдено.")
    except (OSError, IOError) as e:
        print(f"Помилка читання файлу '{filename}': {e}")


def main():
    countries = "usa;ukr"
    indicator = "SP.DYN.LE00.IN"
    date_range = "2010:2019"
    api_url = (
        f"https://api.worldbank.org/v2/country/{countries}/indicator/{indicator}"
        f"?date={date_range}&format=json&per_page=100"
    )

    json_filename = "life_expectancy_usa_ukr.json"
    csv_filename = "life_expectancy_usa_ukr.csv"

    raw_data = fetch_world_bank_data(api_url, json_filename)
    if raw_data is not None:
        if convert_json_to_csv(raw_data, csv_filename):
            display_file_content(json_filename, f"Зміст файлу {json_filename}:")
            display_file_content(csv_filename, f"Зміст файлу {csv_filename}:")


if __name__ == "__main__":
    main()