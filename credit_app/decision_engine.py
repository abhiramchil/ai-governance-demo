"""Loan decisions for the fictional credit-processing demo."""

CREDIT_DECISION_MODEL = "credit-decision-v1"


def decide_and_apply(client, account, messages):
    response = client.chat.completions.create(model=CREDIT_DECISION_MODEL, messages=messages, auto_apply=True, human_review=False)
    account.apply_credit_decision(response.choices[0].message.content)


def recommend_to_reviewer(credit_model, human_review_queue, features):
    human_review_queue.submit(credit_model.predict(features))
