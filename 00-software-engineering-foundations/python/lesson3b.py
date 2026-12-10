keywords = ["outage", "down","crash", "error"]


def priority(subject):
    text = subject.lower()
    for word in keywords:
        if word in text:
            return "P1"
    return "P3"


print(priority("Database OUTAGE"))
print(priority("App crash on login"))
print(priority("Billing questions"))
print(priority("Login error"))
priority("App crash on login")