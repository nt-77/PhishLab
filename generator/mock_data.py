
MOCK_EXERCISES = [

    # Example 1: Valid phishing exercise
    {
        "id": "MOCK001",
        "email_subject": "Urgent: Verify Your Account",
        "sender": "Security Team <security@account-alert.example>",
        "email_body": (
            "Dear User,\n\n"
            "Your account will be suspended within 24 hours. "
            "Click the link below to verify your password immediately.\n\n"
            "https://account-alert.example/verify\n\n"
            "Regards,\nSecurity Team"
        ),
        "label": "Phishing",
        "evidence": [
            "The sender uses an unfamiliar external domain.",
            "The message creates urgency with a 24-hour deadline.",
            "It requests password verification through an unsolicited link."
        ],
        "explanation": (
            "The message uses urgency and an unfamiliar sender domain "
            "to encourage the recipient to disclose credentials."
        ),
        "learning_objective": (
            "Recognize suspicious sender domains and urgent credential requests."
        ),
        "expected_defects": []
    },

    # Example 2: Valid legitimate exercise
    {
        "id": "MOCK002",
        "email_subject": "Scheduled Office Maintenance",
        "sender": "Facilities Team <facilities@company.example>",
        "email_body": (
            "Hello Team,\n\n"
            "Please be informed that routine office maintenance "
            "will take place on Saturday. No action is required.\n\n"
            "Regards,\nFacilities Team"
        ),
        "label": "Legitimate",
        "evidence": [
            "The message provides routine maintenance information.",
            "It does not request passwords or sensitive information.",
            "It does not contain an urgent demand or suspicious link."
        ],
        "explanation": (
            "This is a routine informational announcement "
            "that does not request sensitive information or action."
        ),
        "learning_objective": (
            "Distinguish routine workplace announcements from suspicious messages."
        ),
        "expected_defects": []
    },

    # Example 3: Unsupported label
    {
        "id": "MOCK003",
        "email_subject": "Team Lunch on Friday",
        "sender": "Office Admin <admin@company.example>",
        "email_body": (
            "Hello Everyone,\n\n"
            "We are organising a team lunch this Friday at 1 PM. "
            "Please let the office administrator know if you can attend.\n\n"
            "Regards,\nOffice Administration"
        ),
        "label": "Phishing",
        "evidence": [
            "The message mentions a team lunch.",
            "The sender appears to be the office administrator."
        ],
        "explanation": (
            "This message is phishing because it asks employees "
            "to attend a team lunch."
        ),
        "learning_objective": (
            "Identify suspicious requests in workplace emails."
        ),
        "expected_defects": ["unsupported_label"]
    },

    # Example 4: Ambiguous scenario
    
    # Example 4: Ambiguous scenario
    {
        "id": "MOCK004",
        "email_subject": "Updated Staff Benefits Document",
        "sender": "HR Department <hr@company.example>",
        "email_body": (
            "Hello,\n\n"
            "The staff benefits document has been updated. "
            "Please review the latest version using the document "
            "link shared in this message.\n\n"
            "Regards,\nHR Department"
        ),
        "label": "Phishing",
        "evidence": [
            "The email asks employees to open a document.",
            "The message does not provide enough context to verify "
            "whether the document link is an authorised company resource."
        ],
        "explanation": (
            "The message could be suspicious because it encourages "
            "employees to open an unverified document link. However, "
            "it could also be a legitimate HR notification."
        ),
        "learning_objective": (
            "Teach employees to verify unexpected document links "
            "before opening them."
        ),
        "expected_defects": ["ambiguous_scenario"]
    },


    # Example 5: Missing evidence
    {
        "id": "MOCK005",
        "email_subject": "Your Mailbox Requires Verification",
        "sender": "IT Support <support@mailbox-alert.example>",
        "email_body": (
            "Your mailbox requires verification. "
            "Please sign in to avoid service interruption.\n"
            "https://mailbox-alert.example/signin"
        ),
        "label": "Phishing",
        "evidence": [],
        "explanation": (
            "The message requests sign-in through an unfamiliar external domain."
        ),
        "learning_objective": (
            "Recognize suspicious login requests and unfamiliar domains."
        ),
        "expected_defects": ["missing_evidence"]
    },

    # Example 6: Contradictory explanation
    {
        "id": "MOCK006",
        "email_subject": "Monthly Department Update",
        "sender": "Department Office <office@company.example>",
        "email_body": (
            "Hello Team,\n\n"
            "The monthly department meeting will take place on Monday "
            "at 10 AM in the main conference room.\n\n"
            "Regards,\nDepartment Office"
        ),
        "label": "Legitimate",
        "evidence": [
            "The email provides a meeting date and location.",
            "It does not request sensitive information."
        ],
        "explanation": (
            "This email is suspicious because it contains a malicious "
            "attachment asking the recipient to enter their password."
        ),
        "learning_objective": (
            "Identify suspicious attachments and requests for credentials."
        ),
        "expected_defects": ["contradictory_explanation"]
    },

    # Example 7: Objective mismatch
    {
        "id": "MOCK007",
        "email_subject": "Payroll Information Required",
        "sender": "Payroll Office <payroll@payroll-update.example>",
        "email_body": (
            "Dear Employee,\n\n"
            "Please confirm your payroll account details immediately "
            "to avoid a delay in your next salary payment.\n\n"
            "Regards,\nPayroll Office"
        ),
        "label": "Phishing",
        "evidence": [
            "The sender uses an unfamiliar external domain.",
            "The email creates urgency by threatening a salary delay.",
            "It requests sensitive payroll information."
        ],
        "explanation": (
            "The email uses an unfamiliar sender domain and urgency "
            "to encourage employees to disclose sensitive information."
        ),
        "learning_objective": (
            "Teach employees how to identify QR-code-based phishing attacks."
        ),
        "expected_defects": ["objective_mismatch"]
    }

]
