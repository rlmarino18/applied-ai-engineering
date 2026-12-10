subject = "Server down since 9am"
text = subject.lower()

if "outage" in text or "down" in text:
    print ("P1")
else:
    print ("P3")
