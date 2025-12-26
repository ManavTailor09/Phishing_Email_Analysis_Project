from email import policy
from email.parser import BytesParser

# -------------------------------
# FUNCTION: READ EMAIL FILE
# -------------------------------
def read_email(file_path):
    with open(file_path, 'rb') as file:
        msg = BytesParser(policy=policy.default).parse(file)
    return msg


# -------------------------------
# FUNCTION: CHECK DOMAIN MISMATCH
# -------------------------------
def domain_mismatch(from_addr, return_path):
    try:
        from_domain = from_addr.split('@')[1].replace('>', '').lower()
        return_domain = return_path.split('@')[1].replace('>', '').lower()

        if from_domain != return_domain:
            return True
        return False
    except:
        return True


# -------------------------------
# FUNCTION: CHECK SPF / DKIM / DMARC
# -------------------------------
def check_authentication(auth_results):
    if auth_results:
        auth = auth_results.lower()
        if "spf=fail" in auth:
            return "SPF FAIL"
        if "dkim=fail" in auth:
            return "DKIM FAIL"
        if "dmarc=fail" in auth:
            return "DMARC FAIL"
    return "PASS"


# -------------------------------
# MAIN ANALYSIS FUNCTION
# -------------------------------
def analyze_header():
    file_path = "emails/sample.eml"
    msg = read_email(file_path)

    print("\n========== EMAIL HEADER ANALYSIS ==========\n")

    from_addr = msg['From']
    to_addr = msg['To']
    subject = msg['Subject']
    return_path = msg['Return-Path']
    auth_results = msg.get('Authentication-Results')

    print("From        :", from_addr)
    print("To          :", to_addr)
    print("Subject     :", subject)
    print("Return-Path :", return_path)

    print("\n--- Received Servers ---")
    received = msg.get_all('Received', [])
    for r in received:
        print(r)

    print("\n--- Authentication Results ---")
    print(auth_results)

    mismatch = domain_mismatch(from_addr, return_path)
    auth_status = check_authentication(auth_results)

    print("\n========== PHISHING INDICATORS ==========")
    print("Domain Mismatch :", "YES" if mismatch else "NO")
    print("Auth Status     :", auth_status)

    if mismatch or auth_status != "PASS":
        print("\n🚨 FINAL RESULT: PHISHING EMAIL (HIGH RISK)")
    else:
        print("\n✅ FINAL RESULT: LEGITIMATE EMAIL")


# -------------------------------
# RUN SCRIPT
# -------------------------------
if __name__ == "__main__":
    analyze_header()
