from transformers import AutoTokenizer, AutoModelForSeq2SeqLM


# --------------------------------------------------
# Load Hugging Face model
# --------------------------------------------------

model_name = "google/flan-t5-small"

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)


# --------------------------------------------------
# Function 1: Generate AI Response
# --------------------------------------------------

def generate_response(prompt, **kwargs):

    inputs = tokenizer(
        prompt,
        return_tensors="pt",
        truncation=True
    )

    outputs = model.generate(
        **inputs,
        **kwargs
    )

    return tokenizer.decode(
        outputs[0],
        skip_special_tokens=True
    )


# --------------------------------------------------
# Function 2: Explain Concept
# --------------------------------------------------

def explain_concept(concept):

    prompt = f"""
    Explain {concept} in simple words
    with a small example.
    """

    return generate_response(
        prompt,
        max_new_tokens=100
    )


# --------------------------------------------------
# Function 3: Summarize Text
# --------------------------------------------------

def summarize_text(text):

    prompt = f"""
    Summarize the following text:

    {text}
    """

    return generate_response(
        prompt,
        max_new_tokens=100
    )


# --------------------------------------------------
# Function 4: Ask Question
# --------------------------------------------------

def ask_question(question):

    prompt = f"""
    Answer the following question:

    {question}
    """

    return generate_response(
        prompt,
        max_new_tokens=100
    )


# --------------------------------------------------
# Main Program
# --------------------------------------------------

print("===================================")
print("       SIMPLE AI ASSISTANT")
print("===================================")

print("\n1. Explain a concept")
print("2. Summarize text")
print("3. Ask a question")

choice = input("\nSelect an option: ")


if choice == "1":

    concept = input("\nEnter concept: ")

    result = explain_concept(concept)


elif choice == "2":

    text = input("\nEnter text to summarize: ")

    result = summarize_text(text)


elif choice == "3":

    question = input("\nEnter your question: ")

    result = ask_question(question)


else:

    result = "Invalid option."


print("\n===================================")
print("          AI RESPONSE")
print("===================================")

print(result)