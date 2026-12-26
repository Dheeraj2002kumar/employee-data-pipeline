import json

def load_employees(filename):
    with open(filename, "r") as file:
        return json.load(file)

# validae employee data
def validate_employee(employee):

    required_fields = ["id", "name", "department", "salary"]

    for field in required_fields:
        if field not in employee:
            raise ValueError(f"Missing field: {field}")

        if employee["id"] is None or not isinstance(employee["id"], int):
            raise ValueError("Employee ID must be an integer")

        if not isinstance(employee["name"], str) or not employee["name"].strip():
            raise ValueError("Employee name is missing")

        if not isinstance(employee["department"], str) or not employee["department"].strip():
            raise ValueError("Department is missing")

        if employee["salary"] is None or employee["salary"] == "":
            raise ValueError("Salary is missing")

        salary = int(employee["salary"])

        if salary < 0:
            raise ValueError("Salary cannot be negative")


# Clean employee data
def clean_employee(employee):
    return {
        "id": employee["id"],
        "name": employee["name"].strip().title(),
        "department": employee["department"].strip().upper(),
        "salary": int(employee["salary"])
    }

# Process employee records
def process_employees(employees):
    valid_records = []
    invalid_records = []
    seen_ids = set()
    duplicate_count = 0

    for employee in employees:

        try:
            validate_employee(employee)

            employee_id = employee["id"]

            if employee_id in seen_ids:
                duplicate_count += 1

                invalid_records.append({
                    "record": employee,
                    "reason": "Duplicate employee ID"
                })

                continue

            cleaned = clean_employee(employee)

            seen_ids.add(employee_id)
            valid_records.append(cleaned)

        except (ValueError, TypeError, AttributeError, KeyError) as error:

            invalid_records.append({
                "record": employee,
                "reason": str(error)
            })

    return valid_records, invalid_records, duplicate_count


# save JSON output
def save_json(filename, data):

    with open(filename, "w") as file:
        json.dump(data, file, indent=4)


def main():

    employees = load_employees("employee.json")

    valid, invalid, duplicates = process_employees(employees)

    report = {
        "total_records": len(employees),
        "valid_records": len(valid),
        "invalid": len(invalid),
        "duplicate_records": duplicates
    }

    save_json("valid_employees.json", valid)
    save_json("invalid_employee.json", invalid)
    save_json("pipline_report.json", report)

    print("\n========== Employee Data Pipeline ==============")

    print("Total Records:", len(employees))
    print("Valid Records:", len(valid))
    print("Invalid Records:", len(invalid))
    print("Duplicate Records:", duplicates)

    print("\nPipeline execution completed successfully!")

if __name__ == "__main__":
    main()