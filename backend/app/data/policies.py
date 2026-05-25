POLICIES = {
    "account_balance_inquiry": "Customers can check balance via app, ATM, or by calling hotline 1800-xxxx.",
    "fund_transfer": "Transfers up to 500M VND/day online. Above limit requires branch visit with ID.",
    "loan_inquiry": "Personal loans available 10M-500M VND, 6-60 months, rate from 7.5%/year.",
    "card_services": "Report lost card immediately via hotline. Replacement takes 3-5 business days.",
    "transaction_dispute": "Dispute must be filed within 60 days. Investigation takes up to 15 business days.",
    "general_inquiry": "Please contact our support team for further assistance."
}

def get_policy(intent: str) -> str:
    return POLICIES.get(intent, POLICIES["general_inquiry"])