Para AI – Intelligent AI Coding Assistant

Para AI is an AI-powered coding assistant designed to make software development easier, faster and more productive. Built using Python, Streamlit, Groq LLM API and SQLite, it helps developers and students generate, understand, debug, optimize and document code across multiple programming languages.

The application combines the capabilities of Large Language Models with a user-friendly chat interface, source-code uploads, real-time streaming responses and persistent conversation history.

🚀 Key Features

- AI Coding Chat: Interact with Para AI to ask programming-related questions and get coding assistance.
- Code Generation: Generate code snippets and solutions from natural-language instructions.
- Code Explanation: Understand complex code through clear, structured explanations.
- Bug Detection: Identify potential errors and receive suggestions for fixing them.
- Code Optimization: Improve code readability, efficiency and structure.
- Documentation Generation: Automatically generate documentation for source code.
- Unit Test Generation: Create test cases to help validate program functionality.
- Source Code Upload: Upload code files for AI-powered analysis.
- Streaming Responses: Receive AI responses progressively in real time.
- Persistent Chat History: Store and retrieve conversations using SQLite.
- Multiple Chat Sessions: Create and manage separate conversations.
- Automatic Chat Titles: Generate meaningful titles for conversations.
- Chat Management: View and delete previous conversations.

🛠️ Tech Stack

Technology| Purpose
Python| Core application development
Streamlit| Interactive user interface
Groq API| Large Language Model inference
SQLite| Persistent chat storage
UUID| Unique chat session identification
python-dotenv| Environment variable management
Git & GitHub| Version control and project hosting
Render| Cloud deployment

🏗️ System Architecture

             USER
               |
               v
        STREAMLIT INTERFACE
               |
               v
          SESSION STATE
               |
               v
       AI REQUEST BUILDER
               |
               v
           GROQ API
               |
               v
         AI RESPONSE
               |
          +----+----+
          |         |
          v         v
       DISPLAY    SQLITE
       RESPONSE   DATABASE

⚙️ How It Works

1. The user enters a programming question or uploads a source-code file.
2. Para AI processes the request through its application interface.
3. Relevant conversation context is prepared.
4. The request is sent to the Groq API.
5. The language model generates an appropriate response.
6. The response is streamed to the user.
7. The conversation is saved in the SQLite database.
8. Users can revisit or manage previous chat sessions.

🧠 Core Modules

- User Interface Module: Handles the Streamlit interface and user interactions.
- AI Module: Communicates with the Groq API and generates AI responses.
- Memory Module: Maintains conversation context.
- Database Module: Stores chat sessions and conversation messages.
- File Analyzer Module: Supports source-code uploads and analysis.

🗄️ Database Design

Para AI uses SQLite for persistent conversation storage.

Chats Table

- "chat_id"
- "title"

Chat History Table

- "id"
- "chat_id"
- "role"
- "message"
- "created_at"

💻 Installation and Setup

1. Clone the repository

git clone https://github.com/YOUR_USERNAME/Para-AI.git
cd Para-AI

2. Create a virtual environment

python -m venv venv

Activate it:

Windows

venv\Scripts\activate

Linux / macOS

source venv/bin/activate

3. Install dependencies

pip install -r requirements.txt

4. Configure the Groq API key

Create a ".env" file in the project directory and add your Groq API key using the environment variable name expected by your application. For example:

GROQ_API_KEY=your_groq_api_key

Never upload your API key or ".env" file to GitHub.

5. Run the application

streamlit run app.py

Note: "app.py" is the assumed entry-point filename in this example. Use the actual Streamlit application filename from your repository if it differs.

📁 Suggested Project Structure

Para-AI/
│
├── app.py
├── requirements.txt
├── .env
├── .gitignore
│
├── modules/
│   ├── ai_module.py
│   ├── memory.py
│   ├── database.py
│   └── file_analyzer.py
│
├── database/
│   └── para_ai.db
│
└── README.md

The structure above is illustrative. Update it to match the actual files and folders in your repository.

🎯 Project Objectives

- Simplify programming and software development tasks.
- Help beginners understand programming concepts and code.
- Reduce manual debugging and documentation effort.
- Improve developer productivity through AI assistance.
- Demonstrate practical integration of LLMs into real-world applications.

⚠️ Limitations

- Requires an active internet connection for Groq API access.
- Depends on the availability and usage limits of the Groq API.
- API rate limits may affect request availability.
- SQLite is suitable for lightweight applications but may need to be replaced for larger-scale deployments.

🔮 Future Enhancements

- User authentication and personalized workspaces.
- Cloud-based database integration.
- Voice-enabled coding assistance.
- ZIP file upload and project-level code analysis.
- PDF and DOCX document support.
- GitHub repository analysis.
- Export and search conversation history.
- Multi-model AI integration.

👨‍💻 Developer

Developed by: Shiva Shankar
Institution: Geetanjali College of Engineering and Technology
Branch: Computer Science and Engineering – AI/ML

📜 Conclusion

Para AI demonstrates how Large Language Models can be integrated into a practical software development assistant. By combining AI-powered code assistance, source-code analysis, streaming responses and persistent chat management, the project aims to make programming more accessible and productive.

Para AI – Your Intelligent Companion for Coding.