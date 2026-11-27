"""Employee Attendance System (PS No. 20)

Console app: add employees, mark daily attendance (P/A/L), view report.
Data is stored in attendance.txt as one line per employee:
    E101|Aman|2026-08-01:P,2026-08-02:P
"""

from datetime import datetime

FILE_NAME = "attendance.txt"
VALID_STATUS = ("P", "A", "L")

employees = []  # list of {"id": ..., "name": ..., "records": {date: status}}


# ---------------------------------------------------------------- file handling
def load_data():
    """Load employees from the file at start (file may not exist yet)."""
    employees.clear()
    try:
        with open(FILE_NAME, "r") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split("|")
                emp_id, name = parts[0], parts[1]
                records = {}
                if len(parts) > 2 and parts[2]:
                    for item in parts[2].split(","):
                        date, status = item.split(":")
                        records[date] = status
                employees.append({"id": emp_id, "name": name, "records": records})
    except FileNotFoundError:
        pass


def save_data():
    """Save all employees to the file after every change."""
    with open(FILE_NAME, "w") as f:
        for emp in employees:
            recs = ",".join(f"{d}:{s}" for d, s in emp["records"].items())
            f.write(f"{emp['id']}|{emp['name']}|{recs}\n")


# ---------------------------------------------------------------- helpers
def find_employee(emp_id):
    for emp in employees:
        if emp["id"] == emp_id:
            return emp
    return None


def next_id():
    """IDs start from E101 and go up by one."""
    if not employees:
        return "E101"
    last = max(int(e["id"][1:]) for e in employees)
    return "E" + str(last + 1)


def valid_date(text):
    """True only for real dates written exactly as YYYY-MM-DD."""
    if len(text) != 10:
        return False
    try:
        datetime.strptime(text, "%Y-%m-%d")
        return True
    except ValueError:
        return False


# ---------------------------------------------------------------- features
def add_employee():
    name = input("Name: ").strip()
    if name == "":
        print("Name cannot be empty.")
        return
    emp_id = next_id()
    employees.append({"id": emp_id, "name": name, "records": {}})
    save_data()
    print(f"Employee added: {emp_id} | {name}")


def mark_attendance():
    emp_id = input("Employee ID: ").strip().upper()
    if "," in emp_id:
        # also accept one line like: E101, 2026-08-01, P
        parts = [p.strip() for p in emp_id.split(",")]
        parts += [""] * (3 - len(parts))
        emp_id, date, status = parts[0], parts[1], parts[2].upper()
    else:
        date = input("Date (YYYY-MM-DD): ").strip()
        status = input("Status (P/A/L): ").strip().upper()

    emp = find_employee(emp_id)
    if emp is None:
        print(f"Employee {emp_id} not found.")
        return
    if not valid_date(date):
        print("Invalid date. Use YYYY-MM-DD.")
        return
    if status not in VALID_STATUS:
        print("Invalid status. Enter P, A or L.")
        return
    if date in emp["records"]:
        print(f"Attendance for {date} is already marked.")
        return

    emp["records"][date] = status
    save_data()
    print(f"Attendance marked: {emp['name']} | {date} | {status}")


def show_report():
    emp_id = input("Employee ID: ").strip().upper()
    emp = find_employee(emp_id)
    if emp is None:
        print(f"Employee {emp_id} not found.")
        return

    values = list(emp["records"].values())
    present = values.count("P")
    absent = values.count("A")
    leave = values.count("L")
    total = len(values)

    print(f"{emp['name']}: Present {present} | Absent {absent} | Leave {leave}")
    if total == 0:
        print("Attendance: 0.00% (no records)")
    else:
        print(f"Attendance: {present / total * 100:.2f}%")


# ---------------------------------------------------------------- main
def main():
    load_data()
    while True:
        print("\n1. Add employee")
        print("2. Mark attendance")
        print("3. Report")
        print("4. Exit")
        choice = input("Choose option: ").strip()
        if choice == "1":
            add_employee()
        elif choice == "2":
            mark_attendance()
        elif choice == "3":
            show_report()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Choose 1-4.")


if __name__ == "__main__":
    main()