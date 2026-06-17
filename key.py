import google.generativeai as genai
genai.configure(api_key="please addapi key")
model = genai.GenerativeModel("gemini-2.5-pro")
response = model.generate_content("Hello")
print(response.txt)