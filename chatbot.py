import openai

# Set your API key
openai.api_key = "YOUR_OPENAI_API_KEY"

def chat_with_ai(prompt):
    try:
        response = openai.ChatCompletion.create(
            model="gpt-4o-mini",  
            messages=[{"role": "user", "content": prompt}]
        )
        return response["choices"][0]["message"]["content"]
    except Exception as e:
        return f"Error: {str(e)}"
