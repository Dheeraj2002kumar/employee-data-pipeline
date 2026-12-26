# Employee Data Integration Pipeline

A Python-based data integration pipeline that cleans, validates, transforms, and processes employee records received from an external HR system.

The project demonstrates how to handle real-world data quality issues such as unnecessary spaces, inconsistent capitalization, salary stored as strings, missing values, invalid records, and duplicate employee IDs.

## Project Overview

Companies often receive employee information from multiple external systems. However, incoming data may contain inconsistencies that make it unsuitable for direct database insertion.

This pipeline processes employee records and separates valid data from invalid records for further review.

### Key Features

- **Data Cleaning:** Removes unnecessary spaces and standardizes capitalization.
- **Data Validation:** Checks required fields, employee IDs, names, departments, and salaries.
- **Duplicate Detection:** Identifies duplicate employee IDs using Python sets.
- **Exception Handling:** Handles missing values, invalid data types, and conversion errors.
- **Data Transformation:** Converts salary strings into integers.
- **JSON Export:** Saves valid records, invalid records, and pipeline reports into separate JSON files.
- **Error Reporting:** Stores the reason why each employee record failed validation.

## Project Architecture

```text
External HR System
        |
        v
   Extract Data
        |
        v
  Transform Data
        |
        v
  Validate Records
        |
        v
   +----+----+
   |         |
   v         v
Valid      Invalid
Records    Records
   |         |
   v         v
JSON File  JSON File
   |
   v
Database Ready
```

## Project Structure

```text
employee-data-pipeline/
│
├── employee.json
├── employee_pipeline.py
│
├── valid_employees.json
├── invalid_employees.json
├── pipeline_report.json
│
└── README.md
```

*Note: The three output JSON files are automatically generated when the pipeline executes.*

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Core programming language |
| JSON | Data storage and export |
| Sets | Duplicate detection |
| Functions | Modular code organization |
| Exception Handling | Error management |

## Requirements

- Python 3.10 or higher
- VS Code or any Python-supported IDE
- Terminal

No external Python packages are required.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <your-github-repository-url>
```

### 2. Navigate to the Project Directory

```bash
cd employee-data-pipeline
```

### 3. Run the Pipeline

```bash
python3 employee_pipeline.py
```

## Sample Input

The pipeline reads employee records from the `employee.json` file.

```json
[
    {
        "id": 1,
        "name": " rahul kumar ",
        "department": "IT",
        "salary": "50000"
    },
    {
        "id": 2,
        "name": "PRIYA SHARMA",
        "department": "hr",
        "salary": "45000"
    },
    {
        "id": 3,
        "name": "Amit",
        "department": "Finance",
        "salary": null
    }
]
```

## Data Processing Operations

| Operation | Description |
|---|---|
| Strip | Removes unnecessary spaces |
| Title | Standardizes employee names |
| Upper | Converts department names to uppercase |
| Integer Conversion | Converts salary strings into integers |
| Validation | Checks required fields and data types |
| Duplicate Check | Detects repeated employee IDs |

## Expected Output

For the seven sample employee records:

```text
dheerajkumar@Dheerajs-MacBook-Air employee-data-pipeline % python3 employee_pipeline.py

========== Employee Data Pipeline ==============
Total Records: 1000
Valid Records: 993
Invalid Records: 7
Duplicate Records: 7

Pipeline execution completed successfully!
dheerajkumar@Dheerajs-MacBook-Air employee-data-pipeline % 
```

## Generated Files

After successful execution, the pipeline generates three JSON files.

### 1. valid_employees.json

Stores cleaned and validated employee records ready for database insertion.

### 2. invalid_employees.json

Stores rejected employee records along with their validation failure reasons.

### 3. pipeline_report.json

Stores the pipeline execution summary.

Example:

```json
{
    "total_records": 1000,
    "valid_records": 993,
    "invalid": 7,
    "duplicate_records": 7
}
```

## Screenshots

The following screenshots demonstrate the execution and output of the Employee Data Integration Pipeline.

### 1. Project Structure

Shows the project files and folder organization in VS Code.

![Project Structure](imgs/image.png)

### 2. Input Employee Data

Shows the original employee records stored in `employee.json`.

![Input Employee JSON](imgs/image-1.png)

### 3. Pipeline Execution

Shows the successful execution of the Python pipeline in the terminal.

![Pipeline Execution](imgs/image-2.png)

### 4. Valid Employee Records

Shows cleaned and validated records generated in `valid_employees.json`.

![Valid Employee Records](imgs/image-3.png)

### 5. Invalid Employee Records

Shows rejected records and their corresponding validation error messages.

![Invalid Employee Records](imgs/image-4.png)

### 6. Pipeline Execution Report

Shows the summary of total, valid, invalid, and duplicate employee records.

![Pipeline Report]!(imgs/image-5.png)

*Note: Add your actual screenshots to the `screenshots/` directory using the filenames mentioned above.*

## Error Handling

The pipeline handles common data quality issues, including:

- Missing employee IDs.
- Missing employee names.
- Missing departments.
- Missing salaries.
- Invalid salary formats.
- Negative salaries.
- Duplicate employee IDs.
- Missing required fields.

Invalid records are separated instead of terminating the entire pipeline.


## Learning Outcomes

Through this project, the following concepts are demonstrated:

- Python functions and modular programming.
- Lists, dictionaries, and sets.
- Data cleaning and transformation.
- Data validation techniques.
- Exception handling.
- JSON file operations.
- Data integration pipeline architecture.
- Real-world data quality management.

## Author

**Dheeraj Kumar**

- GitHub: [Dheeraj2002kumar](https://github.com/Dheeraj2002kumar)
- LinkedIn: [dheeraj73](https://linkedin.com/in/dheeraj73)

---

*This project was developed as part of practical learning in Python Data Engineering and Forward Deployed Engineering (FDE).*