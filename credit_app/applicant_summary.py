"""Applicant summaries for loan officers. All customers are synthetic."""


def build_unmasked_messages(applicant):
    return [{"role": "user", "content": f"{applicant.full_name}, SSN {applicant.ssn}, account {applicant.account_number}, phone {applicant.phone}"}]


def summarize_applicant(client, applicant):
    messages_with_unmasked_ssn = build_unmasked_messages(applicant)
    response = client.chat.completions.create(model=SUMMARY_MODEL, messages=messages_with_unmasked_ssn)
    return response.choices[0].message.content


SUMMARY_MODEL = "applicant-summary-v1"
