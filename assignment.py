
departments = [
    "ECE Department",
    "CSE Department",
    "Administration"
]

def assign_department(department):
    if department in departments:
        return f"Complaint assigned to {department}."

    return "Invalid department."

print(assign_department("ECE Department"))
print(assign_department("Administration"))
print(assign_department("Medical Department"))
