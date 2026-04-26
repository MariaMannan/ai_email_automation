from google import genai

client = genai.Client(api_key="AIzaSyBC4_pp0tqL0q0P69rCVrdbqTB9BD9mFqg")

response = client.models.generate_content(
    model="gemini-3.1-flash-lite-preview", contents="Say hello"
)

# models = client.models.list()

# for m in models:
#     print(m.name)
print(response.text)
