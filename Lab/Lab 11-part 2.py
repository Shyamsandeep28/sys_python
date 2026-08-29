from transformers import pipeline

# Load AI model
ai_model = pipeline(
    "text-generation",
    model="google/flan-t5-small"
)

def ask_ai(prompt):
    response = ai_model(
        prompt,
        max_new_tokens=50
    )

    return response[0]["generated_text"]


print("===================================")
print("       AI QUESTION ANSWERING")
print("===================================")

question = input("\nEnter your question: ")

answer = ask_ai(question)

print("\nAI Response:")
print(answer)