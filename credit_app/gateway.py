"""Provider access for the fictional Harbor Lane credit service. Synthetic demo: nothing here is ever called."""
import os

CONSUMER_CHATBOT_URL = "https://consumer-chatbot.example.invalid/v1"  # nonfunctional placeholder endpoint
MODEL = "consumer-chat-default"
SCORING_MODEL = "credit-scorer-v1"


def score_loan_with_chatbot(personal_chatbot_client, messages):
    response = personal_chatbot_client.chat.completions.create(model=MODEL, messages=messages)
    return response.choices[0].message.content


def score_loan_with_embedded_key(messages):
    response = GatewayClient(api_key="sk-demo-fake-not-a-real-key-0000000000000000").chat.completions.create(model=SCORING_MODEL, messages=messages)
    return response.choices[0].message.content


def load_gateway_key():
    gateway_key = os.environ["OPENAI_API_KEY"]  # injected at runtime from the secrets manager, never stored in source
    return gateway_key
