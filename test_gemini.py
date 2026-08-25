from google import genai

key="AIzaSyBw8ndYmS56yU5XE4peL1GXJHJ4fKbshyw"
client = genai.Client(api_key=key)

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Reply with exactly: Gemini connection successful"
)

print(response.text)