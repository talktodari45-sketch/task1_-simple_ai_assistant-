import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load environment variables from a custom file (adjust path if needed)
load_dotenv("config/api.env")

# Retrieve the API key
GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found. Please set it in config/api.env or environment.")

# Initialize the Groq chat model with a valid model name
llm = ChatGroq(
    model="openai/gpt-oss-20b",          # replace with any available Groq model
    groq_api_key=GROQ_API_KEY,
    temperature=0.7
)

# Create output directory
os.makedirs("output_dir", exist_ok=True)
output_path = os.path.join("output_dir", "conversation.txt")

print("Chatbot ready. Type 'exit' to quit.\n")

while True:
    try:
        user_input = input("You: ").strip()
    except (EOFError, KeyboardInterrupt):
        break

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    if not user_input:
        continue

    try:
        # Invoke the model
        response = llm.invoke(user_input)
        answer = response.content
    except Exception as e:
        answer = f"Error: {e}"

    print(f"AI: {answer}\n")

    # Append the exchange to the conversation file
    with open(output_path, "a", encoding="utf-8") as f:
        f.write(f"You: {user_input}\n")
        f.write(f"AI: {answer}\n\n")