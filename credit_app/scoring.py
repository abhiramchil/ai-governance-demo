"""Credit-risk scoring for the fictional production loan service."""


def score_production_loans(client, messages):
    response = client.chat.completions.create(model="credit-risk-model", model_version="latest", messages=messages, risk_tier="high")
    return response.choices[0].message.content
