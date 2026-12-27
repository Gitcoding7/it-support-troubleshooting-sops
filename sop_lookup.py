SOPS = {
    "password": [
        "1. Verify user identity (Employee ID / registered email / manager confirmation).",
        "2. Check account lockout source in Active Directory or Identity Portal.",
        "3. Unlock account, issue temporary password, and force reset on next login.",
        "4. Remind user to update saved credentials on mobile/VPN clients.",
    ],
    "vpn": [
        "1. Confirm user has an active internet connection.",
        "2. Verify MFA/OTP prompt is approved on the user's device.",
        "3. Restart the VPN client and clear cached profile if stuck on 'Connecting'.",
        "4. Check status dashboard for gateway outages before escalating to Network Ops.",
    ],
    "access": [
        "1. Confirm ticket includes business justification and manager approval.",
        "2. Verify user's role/department matches the requested permission group.",
        "3. Provision access in the target system and confirm successful login.",
        "4. Document action taken and resolve the ticket with user confirmation.",
    ],
}

def lookup_sop(issue_keyword):
    key = issue_keyword.strip().lower()
    steps = SOPS.get(key)
    if not steps:
        print(f"No SOP found for '{issue_keyword}'. Available: {', '.join(SOPS.keys())}")
        return
    print(f"\n--- L1 Troubleshooting SOP: {key.upper()} ---")
    for step in steps:
        print(step)

if __name__ == "__main__":
    user_query = input("Enter issue type (password / vpn / access): ")
    lookup_sop(user_query)
