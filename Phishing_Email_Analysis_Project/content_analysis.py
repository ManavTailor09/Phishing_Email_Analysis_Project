suspicious_words = [
    "urgent", "verify", "account locked", "click here",
    "password", "bank", "confirm", "suspended"
]

def analyze_content(text):
    print("\n========== CONTENT ANALYSIS ==========")
    text_lower = text.lower()
    found = []

    for word in suspicious_words:
        if word in text_lower:
            found.append(word)

    if found:
        print("⚠ Suspicious keywords found:", found)
        print("Result: POSSIBLE PHISHING")
    else:
        print("No suspicious keywords")
        print("Result: SAFE")

if __name__ == "__main__":
    with open("emails/sample.eml", "r", errors="ignore") as f:
        analyze_content(f.read())
