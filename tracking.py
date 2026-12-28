
complaints = {
    "CMP001": "Pending",
    "CMP002": "In Progress",
    "CMP003": "Resolved"
}

def track_complaint(complaint_id):
    return complaints.get(complaint_id, "Complaint not found.")

print(track_complaint("CMP001"))
print(track_complaint("CMP002"))
print(track_complaint("CMP999"))
