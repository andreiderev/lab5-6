import json


def save_to_json(data, filename):
    try:
        with open(filename, "w", encoding="utf-8") as json_file:
            json.dump(data, json_file, ensure_ascii=False, indent=4)
        return True
    except (OSError, IOError) as e:
        print(f"Помилка запису у файл '{filename}': {e}")
        return False


def load_and_print_json(filename, title):
    print(f"\n{'=' * 55}")
    print(title)
    print(f"{'=' * 55}")
    try:
        with open(filename, "r", encoding="utf-8") as json_file:
            data = json.load(json_file)
            print(json.dumps(data, ensure_ascii=False, indent=4))
            return data
    except FileNotFoundError:
        print(f"Файл '{filename}' не знайдено.")
    except json.JSONDecodeError as e:
        print(f"Помилка формату JSON у файлі '{filename}': {e}")
    except (OSError, IOError) as e:
        print(f"Помилка читання файлу '{filename}': {e}")
    return None


def search_students(students_dict, target_school, min_grade=7, max_grade=8):
    results = {}
    for student_id, info in students_dict.items():
        if info["school"] == target_school and min_grade <= info["grade"] <= max_grade:
            results[student_id] = {
                "surname": info["surname"],
                "name": info["name"],
                "address": info["address"]
            }
    return results


def main():
    students_dict = {
        "student_1": {"surname": "Коваленко", "name": "Олександр", "address": "вул. Соборна, 12", "school": 10, "grade": 7},
        "student_2": {"surname": "Бондаренко", "name": "Марія", "address": "вул. Харківська, 45", "school": 17, "grade": 9},
        "student_3": {"surname": "Шевченко", "name": "Артем", "address": "просп. Лушпи, 8", "school": 10, "grade": 8},
        "student_4": {"surname": "Мельник", "name": "Софія", "address": "вул. Героїв Сумщини, 3", "school": 12, "grade": 7},
        "student_5": {"surname": "Ткаченко", "name": "Дмитро", "address": "вул. Іллінська, 21", "school": 10, "grade": 10},
        "student_6": {"surname": "Кравченко", "name": "Анна", "address": "вул. Петропавлівська, 64", "school": 17, "grade": 8},
        "student_7": {"surname": "Олійник", "name": "Максим", "address": "вул. Козацький Вал, 5", "school": 10, "grade": 7},
        "student_8": {"surname": "Савченко", "name": "Вікторія", "address": "вул. Троїцька, 19", "school": 12, "grade": 8},
        "student_9": {"surname": "Лисенко", "name": "Іван", "address": "вул. Реміснича, 30", "school": 17, "grade": 7},
        "student_10": {"surname": "Мороз", "name": "Дарина", "address": "вул. Набережна р. Стрілки, 14", "school": 10, "grade": 8}
    }

    initial_json = "students_data.json"
    filtered_json = "filtered_students.json"

    if save_to_json(students_dict, initial_json):
        loaded_data = load_and_print_json(initial_json, f"Початковий словник у файлі {initial_json}:")

        if loaded_data:
            target_school = 10
            found_students = search_students(loaded_data, target_school=target_school, min_grade=7, max_grade=8)
            if save_to_json(found_students, filtered_json):
                load_and_print_json(
                    filtered_json,
                    f"Результати пошуку (школа №{target_school}, 7–8 класи) у {filtered_json}:"
                )


if __name__ == "__main__":
    main()