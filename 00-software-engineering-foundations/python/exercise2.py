subject = "Password reset"
text = subject.lower()

if "invoice" in text or "refund" in text:
    print ("billing")
else:
    print ("other")