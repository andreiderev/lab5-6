import csv


def read_life_expectancy_csv(input_filename):
    data_by_year = {}
    try:
        with open(input_filename, "r", encoding="utf-8", newline="") as csv_file:
            reader = csv.DictReader(csv_file)
            for row in reader:
                year = row["Year"]
                country_code = row["Country Code"]
                value_str = row["Value"]

                if not value_str:
                    continue

                value = float(value_str)
                if year not in data_by_year:
                    data_by_year[year] = {}
                data_by_year[year][country_code] = value

        return data_by_year
    except FileNotFoundError:
        print(f"Помилка: вхідний файл '{input_filename}' не знайдено. Спочатку виконайте Практичну роботу 5.")
    except KeyError as e:
        print(f"Помилка структури CSV-файлу: відсутній стовпець {e}.")
    except ValueError as e:
        print(f"Помилка перетворення числового значення: {e}.")
    except (OSError, IOError) as e:
        print(f"Помилка відкриття або читання файлу '{input_filename}': {e}.")
    return None


def compare_indicators(data_by_year):
    comparison_rows = []
    for year in sorted(data_by_year.keys()):
        year_data = data_by_year[year]
        if "USA" in year_data and "UKR" in year_data:
            usa_val = year_data["USA"]
            ukr_val = year_data["UKR"]
            diff = round(usa_val - ukr_val, 3)

            if diff > 0:
                higher_country = "USA"
            elif diff < 0:
                higher_country = "Ukraine"
            else:
                higher_country = "Equal"

            comparison_rows.append({
                "Year": year,
                "USA (years)": usa_val,
                "Ukraine (years)": ukr_val,
                "Difference (USA - UKR)": diff,
                "Higher Value": higher_country
            })

    return comparison_rows


def save_comparison_csv(comparison_rows, output_filename):
    fieldnames = [
        "Year",
        "USA (years)",
        "Ukraine (years)",
        "Difference (USA - UKR)",
        "Higher Value"
    ]
    try:
        with open(output_filename, "w", encoding="utf-8", newline="") as csv_file:
            writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(comparison_rows)
        return True
    except (OSError, IOError) as e:
        print(f"Помилка збереження файлу '{output_filename}': {e}.")
        return False


def main():
    input_filename = "life_expectancy_usa_ukr.csv"
    output_filename = "comparison_usa_ukr_2010_2019.csv"

    data_by_year = read_life_expectancy_csv(input_filename)
    if data_by_year is None:
        return

    comparison_rows = compare_indicators(data_by_year)
    if not comparison_rows:
        print("Не знайдено спільних даних за роками для США та України.")
        return

    if save_comparison_csv(comparison_rows, output_filename):
        print(f"Результати порівняння успішно збережено у файл '{output_filename}':\n")
        print(f"{'Рік':<6} | {'США (років)':<12} | {'Україна (років)':<16} | {'Різниця (США - УКР)':<20} | {'Вищий показник'}")
        print("-" * 78)
        for row in comparison_rows:
            print(
                f"{row['Year']:<6} | {row['USA (years)']:<12.3f} | "
                f"{row['Ukraine (years)']:<16.3f} | {row['Difference (USA - UKR)']:+<20.3f} | "
                f"{row['Higher Value']}"
            )


if __name__ == "__main__":
    main()