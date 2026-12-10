def category(subject):
    text = subject.lower()
    if "invoice" in text or "refund" in text:
        return "billing"
    else:
        return "other"


print(category("Need a refund"))
print(category("Invoice is wrong"))
print(category("Password reset"))  