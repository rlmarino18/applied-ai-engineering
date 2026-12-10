def priority(subject):
    text = subject.lower()
    if "outage" in text or "down" in text:
        return "P1"
    else:
        return "P3"


("Database OUTAGE")
print(priority("Billing questions"))
print(priority("Server down since 9am"))
print(priority("Server is up"))           