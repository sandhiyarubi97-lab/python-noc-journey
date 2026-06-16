
import csv
with open("employees.csv")as file:
    reader = csv.DictReader(file)
    for row in reader:
        name = row["name"]
        age = int(row[age])
        salary = float(row[salary])
        print(f"{name} earns ${salary} at age ")