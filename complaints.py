
def submit_complaint(name, complaint):
    if not name or not complaint:
        return "Error: All fields are required."

    return "Complaint submitted successfully!"


print(submit_complaint("Mustakim", "Broken classroom fan"))
print(submit_complaint("", "Broken classroom fan"))
