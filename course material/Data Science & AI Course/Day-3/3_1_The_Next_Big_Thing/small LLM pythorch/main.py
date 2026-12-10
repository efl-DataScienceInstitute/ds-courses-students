from transformers import pipeline

# Load the small model (will be downloaded on first run)
print("Loading small LLM (distilgpt2)...")
generator = pipeline(
    "text-generation",
    model="distilgpt2",
    device=-1  # -1 = CPU (use device=0 if you have a GPU)
)

print("\nMini-LLM Chat started!")
print("Type your message and press Enter.")
print("Type 'exit' or 'quit' to stop.\n")

while True:
    user_input = input("You: ").strip()
    
    if user_input.lower() in ["exit", "quit", "q"]:
        print("Goodbye!")
        break
    
    if not user_input:
        continue
    
    # Generate response
    result = generator(
        user_input,
        max_new_tokens=60,      # Response length
        temperature=0.8,        # Creativity (0.7–1.0 works well)
        do_sample=True,
        top_p=0.9,
        pad_token_id=50256
    )
    
    # Show only the newly generated part
    full_text = result[0]["generated_text"]
    response = full_text[len(user_input):].strip()
    
    print(f"Bot: {response}\n")