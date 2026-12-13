from google import genai

MODEL = "gemini-3.5-flash-lite"

client = genai.Client(api_key="YOUR API KEY")


PROMPT = "Write a short story about python programming"

response = client.models.generate_content(
    model = MODEL,
    contents = PROMPT
)

print(response.text)