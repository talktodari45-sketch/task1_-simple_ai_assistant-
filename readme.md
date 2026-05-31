# 🤖 Simple AI Assistant

A lightweight command-line AI assistant built using **LangChain**, **Groq**, and **Python**. The assistant loads API credentials from environment variables, interacts with a Groq language model, and stores conversation history for future reference.

## 📁 Project Structure

```text
sample_proj/
│
├── .venv/
│
├── config/
│   └── api.env
│
├── output_dir/
│   ├── conversation.txt
│   └── output_file.txt
│
├── main.py
├── simple_ai_assistant.py
├── task.txt
├── pyproject.toml
├── uv.lock
├── .python-version
└── README.md
```

---

## 🚀 Features

* AI-powered conversational assistant
* Groq LLM integration through LangChain
* Environment-based API key management
* Conversation logging
* Simple terminal interface
* Easy to extend with additional AI capabilities

---

## 🛠️ Technologies Used

* Python 3.12+
* LangChain
* Groq API
* Python Dotenv
* UV Package Manager

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/sample_proj.git
cd sample_proj
```

### 2. Install Dependencies

Using UV:

```bash
uv sync
```

Or using pip:

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Setup

Create the following file:

```text
config/api.env
```

Add your API key:

```env
GROQ_API_KEY=your_api_key_here
```

---

## ▶️ Running the Assistant

Run the application:

```bash
python main.py
```

or

```bash
python simple_ai_assistant.py
```

---

## 💬 Example Usage

```text
You: Hello
AI: Hi! How can I help you today?

You: Explain machine learning
AI: Machine learning is a field of artificial intelligence that enables systems to learn from data and improve over time.
```

---

## 📝 Conversation Logs

Chat history is automatically saved inside:

```text
output_dir/conversation.txt
```

This allows conversations to be reviewed later.

---

## 🔒 Security

Never upload API keys to GitHub.

Add the following to your `.gitignore`:

```gitignore
config/api.env
.venv/
__pycache__/
output_dir/
```

---

## 🎯 Future Improvements

* Conversation memory
* Streaming responses
* Multi-model support
* Web interface with Streamlit
* Agent-based workflows
* Retrieval-Augmented Generation (RAG)

---

## 📄 License

This project is open-source and available under the MIT License.

---

## 👨‍💻 Author

**Ajithkumar (Dari)**

AI Engineer | Machine Learning Enthusiast | Computer Vision & Agentic AI Developer
