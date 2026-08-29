from transformers import AutoTokenizer, AutoModelForSeq2SeqLM


# Load Hugging Face model
model_name = "google/flan-t5-small"

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)


# Custom function
def ask_ai(prompt):
    inputs = tokenizer(
        prompt,
        return_tensors="pt"
    )

    outputs = model.generate(
        **inputs,
        max_new_tokens=100
    )

    return tokenizer.decode(
        outputs[0],
        skip_special_tokens=True
    )


# Main program
print("===================================")
print("       AI QUESTION ANSWERING")
print("===================================")

question = input("\nEnter your question: ")

answer = ask_ai(question)

print("\nAI Response:")
print(answer)