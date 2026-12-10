billing_keywords = ["invoice", "refund", "charge", "payment"]


def category(subject):
    text = subject.lower()
    for word in billing_keywords:
        if word in text:
            return "billing"
    return "other"


print(priority("Need a REFUND"))
print(priority("Double charge on my card"))
print(priority("Payment failed"))
print(priority("Password reset"))
