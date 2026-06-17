import google.generativeai as genai
genai.configure(api_key="please add api key")
for m in genai.list.list_models():
    print(m.name)