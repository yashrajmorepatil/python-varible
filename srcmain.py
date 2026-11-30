from records import add_student, delete_student, search_student, update_student
from reports import generate_report_text, save_report_card
from storage import load_data, save_data


def _read_marks_list(raw: str) -> list[float]:
    parts = [item.strip() for item in raw.split(",") if item.strip()]
    if not parts:
        raise ValueError("Marks list cannot be empty.")
    return [float(item) for item in parts]


def run_app() -> None:
    records = load_data()

    while True:
        print("\n=== Student Record & Academic Management System (v3) ===")
        print("1. Add Student")
        print("2. Search Student")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Generate & Save Report Card")
        print("6. Save & Exit")

        choice = input("Enter choice (1-6): ").strip()

        try:
            if choice == "1":
                roll = input("Roll Number: ")
                name = input("Student Name: ")
                subjects = [s.strip() for s in input("Subjects (comma-separated): ").split(",") if s.strip()]
                marks = _read_marks_list(input("Marks (comma-separated, 0-100): "))
                attended = int(input("Classes Attended: "))
                total = int(input("Total Classes: "))
                add_student(records, roll, name, subjects, marks, attended, total)
                save_data(records)
                print("Student added and saved.")

            elif choice == "2":
                query = input("Enter Roll Number or Name: ")
                matches = search_student(records, query)
                for st in matches:
                    print(f"\n{st['roll_no']} | {st['name']} | Avg: {st['average']} | "
                          f"Grade: {st['grade']} | Att: {st['attendance']['percentage']}%")

            elif choice == "3":
                roll = input("Roll Number to update: ")
                new_name = input("New Name (press Enter to skip): ").strip()
                raw_marks = input("New Marks comma-separated (press Enter to skip): ").strip()
                raw_att = input("New Attended Classes (press Enter to skip): ").strip()
                raw_tot = input("New Total Classes (press Enter to skip): ").strip()

                update_student(
                    records,
                    roll,
                    name=new_name if new_name else None,
                    marks=_read_marks_list(raw_marks) if raw_marks else None,
                    attended_classes=int(raw_att) if raw_att else None,
                    total_classes=int(raw_tot) if raw_tot else None,
                )
                save_data(records)
                print("Record updated and saved.")

            elif choice == "4":
                roll = input("Roll Number to delete: ")
                removed = delete_student(records, roll)
                save_data(records)
                print(f"Deleted record for {removed['name']} ({removed['roll_no']}).")

            elif choice == "5":
                roll = input("Roll Number for report card: ")
                matches = search_student(records, roll)
                student = matches[0]
                print("\n" + generate_report_text(student))
                saved_path = save_report_card(student)
                print(f"Report saved to: {saved_path}")

            elif choice == "6":
                save_data(records)
                print("All changes saved. Exiting.")
                break

            else:
                print("Invalid choice. Please enter a number between 1 and 6.")

        except ValueError as exc:
            print(f"[Input Error] {exc}")
        except (KeyError, LookupError) as exc:
            print(f"[Record Error] {exc}")
        except Exception as exc:
            print(f"[Unexpected Error] {exc}")


if __name__ == "__main__":
    run_app()