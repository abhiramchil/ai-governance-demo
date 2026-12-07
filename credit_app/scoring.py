"""Credit-risk scoring for the fictional production loan service."""


def score_production_loans(production_client, messages):
    response = production_client.chat.completions.create(model="credit-risk-model-latest", messages=messages)
    return response.choices[0].message.content
