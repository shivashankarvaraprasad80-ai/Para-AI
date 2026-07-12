import uuid
import streamlit as st

from backend.model_loader import ask_para_ai
from backend.memory import initialize_memory, clear_memory
from backend.database import (
    create_chat,
    get_chat_ids,
    load_messages,
    save_message,
    update_chat_title,
    delete_chat,
)
from backend.prompts import (
    welcome_message,
    system_prompt,
)

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Para AI",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# SESSION STATE
# ==========================================

if "chat_id" not in st.session_state:

    chat_id = str(uuid.uuid4())

    create_chat(chat_id, "New Chat")

    st.session_state.chat_id = chat_id

# Chat Memory
initialize_memory()

# Uploaded File
if "file_name" not in st.session_state:
    st.session_state.file_name = ""

if "file_content" not in st.session_state:
    st.session_state.file_content = ""

# Streamed Answer
if "last_answer" not in st.session_state:
    st.session_state.last_answer = ""

# Current Uploaded File Object
if "uploaded_file" not in st.session_state:
    st.session_state.uploaded_file = None

# ==========================================
# HELPER FUNCTIONS
# ==========================================

def get_chat_title(text):

    text = text.strip()

    if len(text) > 35:
        text = text[:35] + "..."

    return text
# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.title("🤖 Para AI")
    st.caption("Your Intelligent AI Software Engineer")

    st.divider()

    # ======================================
    # NEW CHAT
    # ======================================

    if st.button(
        "➕ New Chat",
        use_container_width=True
    ):


        chat_id = str(uuid.uuid4())

        create_chat(
            chat_id,
            "New Chat"
        )

        st.session_state.chat_id = chat_id
        
        st.session_state.messages = [
            {
                "role": "system",
                "content": system_prompt
            }
        ]
        st.session_state.file_name = ""
        st.session_state.file_content = ""
        st.session_state.uploaded_file = None
        

        st.rerun()

  #  st.divider()

    # ======================================
    # CHAT HISTORY
    # ======================================

    st.subheader("💬 Chat History")

    chats = get_chat_ids()

    if not chats:

        st.info("No previous chats.")

    else:

      for chat_id, title in chats:
    
       col1, col2 = st.columns([5,1])

       with col1:

        if st.button(
            f"💬 {title}",
            key=f"chat_{chat_id}",
            use_container_width=True
        ):

            st.session_state.chat_id = chat_id

            st.session_state.messages = [
                {
                    "role": "system",
                    "content": system_prompt
                }
            ]

            history = load_messages(chat_id)

            for role, message in history:

                st.session_state.messages.append(
                    {
                        "role": role,
                        "content": message
                    }
                )

            st.rerun()

       with col2:

        if st.button(
            "🗑️",
            key=f"delete_{chat_id}",
            use_container_width=True
        ):

            delete_chat(chat_id)

            # If current chat is deleted,
            # create a fresh one.
            if st.session_state.chat_id == chat_id:

                clear_memory()

                new_chat = str(uuid.uuid4())

                create_chat(
                    new_chat,
                    "New Chat"
                )

                st.session_state.chat_id = new_chat

                initialize_memory()

            st.rerun()

    st.divider()

    # ======================================
    # FEATURES
    # ======================================

    st.markdown("### 🚀 Features")

    st.markdown("""
- 💬 AI Coding Assistant
- 📖 Explain Code
- 🐞 Find Bugs
- ⚡ Optimize Code
- 📄 Generate Documentation
- 🧪 Generate Unit Tests
- 📂 Upload Source Code
""")

    st.divider()

    st.caption("🚀 Para AI v1.0")
    # ==========================================
# MAIN PAGE
# ==========================================

st.title("🤖 Para AI")
st.caption(welcome_message)

# ==========================================
# CLEAR CURRENT CHAT
# ==========================================

if st.button(
    "🗑️ Clear Current Chat",
    use_container_width=True
):

    clear_memory()

    st.session_state.file_name = ""
    st.session_state.file_content = ""
    st.session_state.uploaded_file = None

    initialize_memory()

    st.rerun()

# ==========================================
# DISPLAY CHAT
# ==========================================

for message in st.session_state.messages:

    if message["role"] == "system":
        continue

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ==========================================
# FILE UPLOADER
# ==========================================

uploaded_file = st.file_uploader(
    "📂 Upload your source code",
    type=[
        "py",
        "java",
        "c",
        "cpp",
        "js",
        "html",
        "css",
        "sql",
        "txt"
    ],
    key="file_uploader"
)

# Save uploaded file permanently
if uploaded_file is not None:

    st.session_state.uploaded_file = uploaded_file

    st.session_state.file_name = uploaded_file.name

    st.session_state.file_content = (
        uploaded_file.read().decode("utf-8")
    )

# ==========================================
# AI TOOLS
# ==========================================

explain = False
bugs = False
optimize = False
docs = False
tests = False

if st.session_state.file_content:

    st.success(
        f"✅ Uploaded: {st.session_state.file_name}"
    )

    with st.expander(
        "📄 View Uploaded Code",
        expanded=False
    ):
        st.code(
            st.session_state.file_content,
            language="python"
        )

    st.markdown("### 🛠️ AI Tools")

    col1, col2 = st.columns(2)
    col3, col4 = st.columns(2)

    explain = col1.button(
        "📖 Explain Code",
        key="btn_explain",
        use_container_width=True
    )

    bugs = col2.button(
        "🐞 Find Bugs",
        key="btn_bugs",
        use_container_width=True
    )

    optimize = col3.button(
        "⚡ Optimize",
        key="btn_optimize",
        use_container_width=True
    )

    docs = col4.button(
        "📄 Generate Docs",
        key="btn_docs",
        use_container_width=True
    )

    tests = st.button(
        "🧪 Generate Tests",
        key="btn_tests",
        use_container_width=True
    )
    # ==========================================
# CHAT INPUT
# ==========================================

user_prompt = st.chat_input(
    "💬 Ask Para AI anything..."
)

prompt = user_prompt

# ==========================================
# AI TOOL ACTIONS
# ==========================================

if explain:
    prompt = "EXPLAIN_UPLOADED_CODE"

elif bugs:
    prompt = "FIND_BUGS"

elif optimize:
    prompt = "OPTIMIZE_CODE"

elif docs:
    prompt = "GENERATE_DOCUMENTATION"

elif tests:
    prompt = "GENERATE_UNIT_TESTS"

# Nothing to process
if not prompt:
    st.stop()

# ==========================================
# DISPLAY USER MESSAGE
# ==========================================

with st.chat_message("user"):
    st.markdown(prompt)

st.session_state.messages.append(
    {
        "role": "user",
        "content": prompt
    }
)

save_message(
    st.session_state.chat_id,
    "user",
    prompt
)

# ==========================================
# UPDATE CHAT TITLE
# ==========================================

user_messages = [
    msg
    for msg in st.session_state.messages
    if msg["role"] == "user"
]

if len(user_messages) == 1:

    title = get_chat_title(
        user_messages[0]["content"]
    )

    update_chat_title(
        st.session_state.chat_id,
        title
    )
   # st.rerun

# ==========================================
# BUILD AI CONTEXT
# ==========================================

messages = [
    {
        "role": "system",
        "content": system_prompt
    }
]

# Previous conversation

for msg in st.session_state.messages:

    if msg["role"] != "system":

        messages.append(msg)

# Uploaded file

if st.session_state.file_content and prompt in ["EXPLAIN_UPLOADED_CODE","FIND_BUGS","OPTIMIZE_CODE","GENERATE_DOCUMENTATION","GENERATE_UNIT_TESTS"]:

  messages.append(
        {
            "role": "system",
            "content": f"""
The user has uploaded a source code file.

Filename:
{st.session_state.file_name}

Source Code:
--------------------------------

{st.session_state.file_content}

--------------------------------

You MUST use this uploaded source code
to answer the user's request.

Interpret these commands:

EXPLAIN_UPLOADED_CODE
→ Explain ONLY the uploaded code.

FIND_BUGS
→ Find bugs ONLY in the uploaded code.

OPTIMIZE_CODE
→ Optimize ONLY the uploaded code.

GENERATE_DOCUMENTATION
→ Generate documentation ONLY for the uploaded code.

GENERATE_UNIT_TESTS
→ Generate unit tests ONLY for the uploaded code.

Never introduce yourself.

Never greet the user.

Never ignore the uploaded file.

Never ask the user to upload it again.
"""
        }
    )
    # ==========================================
# AI RESPONSE
# ==========================================

with st.chat_message("assistant"):

    with st.spinner("🤖 Para AI is analyzing..."):

        try:
           # st.write(messages)

            response = ask_para_ai(messages)

            answer = ""

            placeholder = st.empty()

            for chunk in response:

                try:

                    token = chunk.choices[0].delta.content or ""

                    if token:

                        answer += token

                        placeholder.markdown(answer)

                except Exception:
                    continue

        except Exception as e:

         answer = f"❌ Error: {e}"

         st.error(answer)
            
# ==========================================
# SAVE ASSISTANT MESSAGE
# ==========================================

if answer:

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    save_message(
        st.session_state.chat_id,
        "assistant",
        answer
    )