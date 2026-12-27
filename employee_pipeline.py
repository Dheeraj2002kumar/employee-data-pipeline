
import json
import logging

# Configure application logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)


# 1. Load employee data
def load_employees(filename):

    try:
        with open(filename, "r", encoding="utf-8") as file:
            employees = json.load(file)

        if not isinstance(employees, list):
            raise ValueError("Input JSON must contain a list of employees")

        logger.info("Loaded %d employee records", len(employees))
        return employees

    except FileNotFoundError:
        logger.error("Input file not found: %s", filename)
        raise

    except json.JSONDecodeError:
        logger.error("Invalid JSON format in %s", filename)
        raise


# 2. Validate employee data
def validate_employee(employee):

    if not isinstance(employee, dict):
        raise ValueError("Employee record must be a dictionary")

    required_fields = ["id", "name", "department", "salary"]

    for field in required_fields:
        if field not in employee:
            raise ValueError(f"Missing field: {field}")

    employee_id = employee["id"]

    if isinstance(employee_id, bool) or not isinstance(employee_id, int):
        raise ValueError("Employee ID must be an integer")

    if employee_id <= 0:
        raise ValueError("Employee ID must be positive")

    name = employee["name"]

    if not isinstance(name, str) or not name.strip():
        raise ValueError("Employee name is missing")

    department = employee["department"]

    if not isinstance(department, str) or not department.strip():
        raise ValueError("Department is missing")

    salary = employee["salary"]

    if isinstance(salary, (bool, float)) or salary is None:
        raise ValueError("Salary must be a whole number")

    if isinstance(salary, str):
        if not salary.strip().isdigit():
            raise ValueError("Salary must contain whole-number digits")

        salary = int(salary)

    elif isinstance(salary, int):
        pass

    else:
        raise ValueError("Invalid salary type")

    if salary < 0:
        raise ValueError("Salary cannot be negative")


# 3. Clean employee data
def clean_employee(employee):

    return {
        "id": employee["id"],
        "name": employee["name"].strip().title(),
        "department": employee["department"].strip().upper(),
        "salary": int(employee["salary"])
    }


# 4. Process employee records
def process_employees(employees):

    valid_records = []
    invalid_records = []
    duplicate_records = []

    seen_ids = set()

    for employee in employees:

        try:
            validate_employee(employee)

            employee_id = employee["id"]

            # Duplicate detection
            if employee_id in seen_ids:

                duplicate_records.append({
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

    logger.info(
        "Processing completed: valid=%d invalid=%d duplicates=%d",
        len(valid_records),
        len(invalid_records),
        len(duplicate_records)
    )

    return valid_records, invalid_records, duplicate_records


# 5. Save JSON output
def save_json(filename, data):

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

    logger.info("Output saved: %s", filename)


# 6. Main application
def main():

    try:
        employees = load_employees("employee.json")

        valid, invalid, duplicates = process_employees(employees)

        report = {
            "total_records": len(employees),
            "valid_records": len(valid),
            "invalid_records": len(invalid),
            "duplicate_records": len(duplicates),
            "rejected_records": len(invalid) + len(duplicates)
        }

        save_json("valid_employees.json", valid)
        save_json("invalid_employees.json", invalid)
        save_json("duplicate_employees.json", duplicates)
        save_json("pipeline_report.json", report)

        print("\n========== EMPLOYEE DATA PIPELINE ==========")

        for key, value in report.items():
            print(f"{key.replace('_', ' ').title()}: {value}")

        print("\nPipeline processing completed.")

    except (FileNotFoundError, json.JSONDecodeError, ValueError) as error:
        logger.error("Pipeline execution failed: %s", error)


if __name__ == "__main__":
    main()
