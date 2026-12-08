
import streamlit as st
import chat_bot as cb
from sentence_transformers import SentenceTransformer
import pandas as pd
import html
import logging
import uuid
from concurrent.futures import ThreadPoolExecutor


# --------------------------------------------------
# 1. Configure the Streamlit page
# --------------------------------------------------

st.set_page_config(
    page_title="CollegeBot",
    layout="wide"
)


# --------------------------------------------------
# 2. Configure application logging
# --------------------------------------------------

logging.basicConfig(
    filename="collegebot.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


# --------------------------------------------------
# 3. Apply black and blue interface styling
# --------------------------------------------------

st.markdown("""

<style>

/* =========================================
   1. MAIN APPLICATION
========================================= */

.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background-color: #FFFFFF !important;
    color: #20242C !important;
}

/* Main content text */
.stApp,
.stApp p,
.stApp label,
.stApp span,
.stApp h1,
.stApp h2,
.stApp h3 {
    color: #20242C;
}

/* =========================================
   2. SIDEBAR
========================================= */

[data-testid="stSidebar"],
[data-testid="stSidebar"] > div:first-child {
    background-color: #F3F3F0 !important;
}

/* Sidebar text */
[data-testid="stSidebar"],
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] label {
    color: #292D34 !important;
}

/* Sidebar buttons */
[data-testid="stSidebar"] button {
    border-radius: 9px !important;
    transition: background-color 0.2s ease,
                border-color 0.2s ease !important;
}

/* Active chat button */
[data-testid="stSidebar"] button[kind="primary"] {
    background-color: #82A68B !important;
    color: #FFFFFF !important;
    border: 1px solid #82A68B !important;
}

/* Inactive chat buttons */
[data-testid="stSidebar"] button[kind="secondary"] {
    background-color: transparent !important;
    color: #292D34 !important;
    border: 1px solid transparent !important;
}

/* Inactive button hover */
[data-testid="stSidebar"] button[kind="secondary"]:hover {
    background-color: #E8EAE5 !important;
    border-color: #E0E3DC !important;
}

/* Sidebar divider */
[data-testid="stSidebar"] hr {
    border-color: #DDDFD9 !important;
}

/* =========================================
   3. CHAT MESSAGE ALIGNMENT
========================================= */

.chat-row {
    display: flex;
    width: 100%;
    margin: 14px 0;
}

.user-row {
    justify-content: flex-end;
}

.assistant-row {
    justify-content: flex-start;
}

/* =========================================
   4. COMMON MESSAGE BUBBLE
========================================= */

.chat-bubble {
    max-width: 75%;
    padding: 13px 18px;
    border-radius: 16px;
    font-size: 15px;
    line-height: 1.65;
    overflow-wrap: anywhere;
    box-shadow: none !important;
}

/* User message */
.user-bubble {
    background-color: #292D34 !important;
    color: #FFFFFF !important;
    border: 1px solid #292D34 !important;
    border-bottom-right-radius: 4px !important;
}

/* Force user text to white */
.user-bubble,
.user-bubble * {
    color: #FFFFFF !important;
}

/* Assistant message */
.assistant-bubble {
    background-color: #F0F1EF !important;
    color: #292D34 !important;
    border: 1px solid #E8EAE6 !important;
    border-bottom-left-radius: 4px !important;
}

/* Force assistant text to dark */
.assistant-bubble,
.assistant-bubble * {
    color: #292D34 !important;
}

/* =========================================
   5. CHAT INPUT OUTER CONTAINER
========================================= */

div[data-testid="stChatInput"] {
    background-color: #FAFAF8 !important;
    border: none !important;
    outline: none !important;
    box-shadow: none !important;
}

/* Chat input wrapper */
div[data-testid="stChatInput"] > div {
    background-color: #FFFFFF !important;
    border: 1px solid #DCDDDA !important;
    border-radius: 14px !important;
    outline: none !important;
    box-shadow: 0 2px 8px rgba(32, 36, 44, 0.04) !important;
}

/* Textarea container */
div[data-testid="stChatInput"] div[data-baseweb="textarea"] {
    background-color: #FFFFFF !important;
    border: none !important;
    border-radius: 12px !important;
    outline: none !important;
    box-shadow: none !important;
}

/* Typed message */
div[data-testid="stChatInput"] textarea {
    background-color: #FFFFFF !important;
    color: #292D34 !important;
    -webkit-text-fill-color: #292D34 !important;
    caret-color: #82A68B !important;
    opacity: 1 !important;
    outline: none !important;
    box-shadow: none !important;
}

/* Placeholder */
div[data-testid="stChatInput"] textarea::placeholder {
    color: #92969D !important;
    -webkit-text-fill-color: #92969D !important;
    opacity: 1 !important;
}

/* Input focus state - neutral grey */
div[data-testid="stChatInput"]:focus-within,
div[data-testid="stChatInput"] > div:focus-within,
div[data-testid="stChatInput"] div[data-baseweb="textarea"]:focus-within {
    border-color: #DCDDDA !important;
    outline: none !important;
    box-shadow: none !important;
}

/* Remove focus outline from typing area */
div[data-testid="stChatInput"] textarea:focus,
div[data-testid="stChatInput"] textarea:focus-visible {
    outline: none !important;
    box-shadow: none !important;
}

/* =========================================
   6. SEND BUTTON
========================================= */

div[data-testid="stChatInput"] button {
    background-color: #292D34 !important;
    color: #FFFFFF !important;
    border: 1px solid #292D34 !important;
    border-radius: 10px !important;
    box-shadow: none !important;
    transition: background-color 0.2s ease !important;
}

div[data-testid="stChatInput"] button:hover {
    background-color: #41464F !important;
    border-color: #41464F !important;
}

/* =========================================
   7. GENERAL BUTTONS
========================================= */

.stApp button {
    border-radius: 9px !important;
    transition: all 0.2s ease !important;
}

/* Primary buttons */
.stApp button[kind="primary"] {
    background-color: #292D34 !important;
    color: #FFFFFF !important;
    border: 1px solid #292D34 !important;
}

/* Primary button hover */
.stApp button[kind="primary"]:hover {
    background-color: #41464F !important;
    border-color: #41464F !important;
}

/* Secondary buttons */
.stApp button[kind="secondary"] {
    background-color: #FFFFFF !important;
    color: #292D34 !important;
    border: 1px solid #DCDDDA !important;
}

/* Secondary button hover */
.stApp button[kind="secondary"]:hover {
    background-color: #F0F1EF !important;
    border-color: #BFC5BB !important;
}

/* =========================================
   8. DIVIDERS AND BORDERS
========================================= */

/* Main divider */
.stApp hr {
    border-color: #E5E7E2 !important;
}

/* =========================================
   9. SELECTION AND FOCUS
========================================= */

/* Neutral keyboard focus for other controls */
.stApp button:focus-visible,
.stApp a:focus-visible {
    outline: 2px solid #DCDDDA !important;
    outline-offset: 2px !important;
}

/* Text selection */
.stApp ::selection {
    background-color: #DCE8DC;
    color: #20242C;
}

/* =========================================
   10. SIDEBAR BUTTON FINAL OVERRIDE
========================================= */

/* Default sidebar buttons */
[data-testid="stSidebar"] button {
    background-color: #FFFFFF !important;
    color: #292D34 !important;
    border: 1px solid #E5E7E2 !important;
    border-radius: 9px !important;
    box-shadow: none !important;
}

/* Sidebar button text */
[data-testid="stSidebar"] button * {
    color: #292D34 !important;
}

/* Active recent session */
[data-testid="stSidebar"] button[kind="primary"] {
    background-color: #E8EAE5 !important;
    color: #292D34 !important;
    border: 1px solid #DCDDDA !important;
}

/* Inactive sidebar buttons */
[data-testid="stSidebar"] button[kind="secondary"] {
    background-color: #FFFFFF !important;
    color: #292D34 !important;
    border: 1px solid #E5E7E2 !important;
}

/* Sidebar button hover */
[data-testid="stSidebar"] button:hover {
    background-color: #F0F1EF !important;
    border-color: #DCDDDA !important;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# LANDING PAGE NAVIGATION
# --------------------------------------------------

if "app_page" not in st.session_state:
    st.session_state.app_page = "landing"


# --------------------------------------------------
# LANDING PAGE
# --------------------------------------------------

if st.session_state.app_page == "landing":

    # Center the landing page content
    left, center, right = st.columns([1, 5, 1])

    with center:

        st.write("")

        # Product introduction
        st.markdown("""
        <div style="margin-bottom: 12px;">
            <span style="
                background: #E8EEE8;
                color: #52765B;
                padding: 7px 13px;
                border-radius: 20px;
                font-size: 13px;
                font-weight: 600;
            ">
                AI-POWERED UNIVERSITY ASSISTANT
            </span>
        </div>
        """, unsafe_allow_html=True)

        st.title("CollegeBot")

        st.markdown("""
        <div style="
            font-size: 32px;
            font-weight: 700;
            color: #292D34;
            line-height: 1.3;
            margin-bottom: 15px;
        ">
            Your University Data,<br>
            One Conversation Away.
        </div>

        <div style="
            color: #626770;
            font-size: 16px;
            line-height: 1.8;
            max-width: 750px;
        ">
            CollegeBot is an AI-powered university data assistant
            designed to help users access and explore university
            information through natural language.

            Ask questions about students, branches, faculty,
            fees, placements and university statistics.
        </div>
        """, unsafe_allow_html=True)

        st.divider()

        # Login section
        st.markdown("""
        <div style="
            background-color: #F3F3F0;
            padding: 25px;
            border-radius: 12px;
            border: 1px solid #E5E7E2;
            margin-top: 15px;
            margin-bottom: 15px;
        ">
            <div style="
                font-size: 23px;
                font-weight: 650;
                color: #292D34;
                margin-bottom: 6px;
            ">
                Ready to explore?
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <style>
        div.stButton > button[kind="primary"],
        div.stButton > button[kind="primary"] p {
            color: #FFFFFF !important;
        }
        </style>
        """, unsafe_allow_html=True)

        if st.button(
            "Login to CollegeBot  →",
            type="primary",
            use_container_width=True,
            key="landing_login"
        ):
            st.session_state.app_page = "chat"
            st.rerun()

        st.divider()

        # Capabilities
        st.subheader("What can you do with CollegeBot?")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("### :mag: Information Retrieval")
            st.write(
                "Find specific information from university "
                "records, including student details, faculty "
                "information and branch details."
            )

        with col2:
            st.markdown("### :bar_chart: Data Analytics")
            st.write(
                "Ask analytical questions involving counts, "
                "totals, averages, maximums and minimums."
            )

        col3, col4 = st.columns(2)

        with col3:
            st.markdown("### :books: University Information")
            st.write(
                "Explore fee structures, departments, "
                "administration and academic information."
            )

        with col4:
            st.markdown("### :speech_balloon: Natural Language")
            st.write(
                "Interact with university data using "
                "ordinary questions instead of database queries."
            )

        st.divider()

        # Data coverage
        st.subheader("Explore university data")

        data1, data2, data3 = st.columns(3)

        with data1:
            st.markdown("**Students & Branches**")
            st.caption("Academic records and branch statistics")

        with data2:
            st.markdown("**Faculty & Administration**")
            st.caption("Employee and department information")

        with data3:
            st.markdown("**Fees & Placements**")
            st.caption("Financial and placement statistics")

        
        st.caption(
            "CollegeBot Demonstration | "
            "This application uses synthetic university data. "
            "It does not represent official university records."
        )

    # Prevent chatbot interface from loading on landing page
    st.stop()



# --------------------------------------------------
# 4. Initialize chat session state
# --------------------------------------------------

if "chats" not in st.session_state:
    st.session_state.chats = []

if "active_chat_id" not in st.session_state:
    st.session_state.active_chat_id = None

if "pending_requests" not in st.session_state:
    st.session_state.pending_requests = {}


# --------------------------------------------------
# 5. Create a background thread pool
# --------------------------------------------------

@st.cache_resource
def get_executor():

    return ThreadPoolExecutor(max_workers=8)


executor = get_executor()


# --------------------------------------------------
# 6. Create a new conversation
# --------------------------------------------------

def create_new_chat():

    chat_id = str(uuid.uuid4())

    new_chat = {
        "id": chat_id,
        "title": "New chat",
        "messages": []
    }

    st.session_state.chats.append(new_chat)

    st.session_state.active_chat_id = chat_id


# --------------------------------------------------
# 7. Find a conversation using its ID
# --------------------------------------------------

def get_chat_by_id(chat_id):

    for chat in st.session_state.chats:

        if chat["id"] == chat_id:
            return chat

    return None


# --------------------------------------------------
# 8. Get the currently active conversation
# --------------------------------------------------

def get_active_chat():

    return get_chat_by_id(
        st.session_state.active_chat_id
    )


# --------------------------------------------------
# 9. Load the embedding model once
# --------------------------------------------------

@st.cache_resource
def load_embedding_model():

    model = SentenceTransformer(
        "all-MiniLM-L6-v2"
    )

    return model


# --------------------------------------------------
# 10. Load university Excel sheets once
# --------------------------------------------------

@st.cache_resource
def load_sheets():

    file = "data/datapoints.xlsx"

    all_sheets = pd.read_excel(
        file,
        sheet_name=None
    )

    return all_sheets


# --------------------------------------------------
# 11. Load ChromaDB collection once
# --------------------------------------------------

@st.cache_resource
def load_collection():

    client, collection = cb.loading_collection()

    return client, collection


# --------------------------------------------------
# 12. Run the chatbot in a background thread
# --------------------------------------------------

def run_chatbot_task(
    question,
    model,
    client,
    collection,
    all_sheets
):

    return cb.run_chatbot(
        question,
        model,
        client,
        collection,
        all_sheets
    )


# --------------------------------------------------
# 13. Collect a completed background request
# --------------------------------------------------

def finish_pending_request(chat_id):

    future = st.session_state.pending_requests.get(
        chat_id
    )

    if future is None:
        return

    if not future.done():
        return

    # Remove the completed request
    del st.session_state.pending_requests[chat_id]

    # Find the original conversation
    chat = get_chat_by_id(chat_id)

    if chat is None:
        return

    # Retrieve the answer and handle errors
    try:

        answer = future.result()

    except ConnectionError:

        logging.exception(
            "Connection error while running CollegeBot."
        )

        answer = (
            "The AI model isn't running. "
            "Start Ollama and try again."
        )

    except Exception:

        logging.exception(
            "Unexpected error while running CollegeBot."
        )

        answer = (
            "Something went wrong. Please try again."
        )

    # Save the answer in its original conversation
    chat["messages"].append({
        "role": "assistant",
        "content": answer
    })


# --------------------------------------------------
# 14. Escape and display chat messages
# --------------------------------------------------

def render_message(role, content):

    safe_content = html.escape(str(content))

    safe_content = safe_content.replace(
        "\n",
        "<br>"
    )

    if role == "user":

        row_class = "user-row"
        bubble_class = "user-bubble"

    else:

        row_class = "assistant-row"
        bubble_class = "assistant-bubble"

    st.markdown(
        f"""
        <div class="chat-row {row_class}">
            <div class="chat-bubble {bubble_class}">
                {safe_content}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


# --------------------------------------------------
# 15. Create the initial conversation
# --------------------------------------------------

if not st.session_state.chats:

    create_new_chat()


# --------------------------------------------------
# 16. Display sidebar navigation
# --------------------------------------------------

with st.sidebar:

    st.title("CollegeBot")

    st.divider()

    # New chat button is separate from chat history
    if st.button(
        "＋ New chat",
        key="new_chat_button",
        use_container_width=True
    ):

        create_new_chat()

        st.rerun()

    st.divider()

    st.subheader("Recent sessions")

    # Exclude empty conversations from recent sessions
    recent_chats = [
        chat
        for chat in reversed(st.session_state.chats)
        if chat["messages"]
    ]

    # Display only conversations containing questions
    for chat in recent_chats:

        is_active = (
            chat["id"] == st.session_state.active_chat_id
        )

        button_label = (
            f"● {chat['title']}"
            if is_active
            else chat["title"]
        )

        # Unique button for each conversation
        if st.button(
            button_label,
            key=f"history_{chat['id']}",
            use_container_width=True,
            type="primary" if is_active else "secondary"
        ):

            # Change only the active conversation ID
            st.session_state.active_chat_id = chat["id"]

            st.rerun()

    st.divider()

    # Example questions
    st.subheader("Example questions")

    st.write("• Who is the HOD of CSE?")

    st.write("• What is the minimum attendance among students?")

    st.write("• What is the fee structure of AI?")

    st.write("•  Tell me about the Data Science branch")


# --------------------------------------------------
# 17. Display application heading and greeting
# --------------------------------------------------

st.title("CollegeBot")

st.divider()

st.subheader("Hello, Chairman!")

st.write(
    "Ask about students, branches, faculty, fees and placements. "
    "Answers come from the university data."
)

st.divider()


# --------------------------------------------------
# 18. Display and refresh the active conversation
# --------------------------------------------------

@st.fragment(run_every=1)
def display_active_chat():

    active_chat = get_active_chat()

    if active_chat is None:
        return

    # Check for completed requests
    finish_pending_request(active_chat["id"])

    # Display saved conversation messages
    for message in active_chat["messages"]:

        render_message(
            message["role"],
            message["content"]
        )

    # Show waiting status while processing
    if active_chat["id"] in st.session_state.pending_requests:

        st.caption(
            "Thinking... this can take up to a minute on a laptop CPU."
        )


display_active_chat()


# --------------------------------------------------
# 19. Accept a question from the user
# --------------------------------------------------

user_question = st.chat_input(
    "Ask your question..."
)


# --------------------------------------------------
# 20. Validate and process the question
# --------------------------------------------------

if user_question is not None:

    # Reject empty questions
    if not user_question.strip():

        st.error("Please type a question.")

    else:

        active_chat = get_active_chat()

        if active_chat is not None:

            chat_id = active_chat["id"]

            # Collect any previously completed request
            finish_pending_request(chat_id)

            # Avoid multiple simultaneous questions in one chat
            if chat_id in st.session_state.pending_requests:

                st.warning(
                    "Please wait for the current answer before asking another question in this chat."
                )

            else:

                # Store the original question exactly as typed
                active_chat["messages"].append({
                    "role": "user",
                    "content": user_question
                })

                # Generate title from the first question
                if len(active_chat["messages"]) == 1:

                    if len(user_question) > 30:

                        active_chat["title"] = (
                            user_question[:27] + "..."
                        )

                    else:

                        active_chat["title"] = user_question

                # Normalize the question for backend processing
                question = cb.normalize_question(
                    user_question,
                    cb.branch_map
                )

                # Load cached backend resources
                client, collection = load_collection()

                model = load_embedding_model()

                all_sheets = load_sheets()

                # Submit the question to the background executor
                future = executor.submit(
                    run_chatbot_task,
                    question,
                    model,
                    client,
                    collection,
                    all_sheets
                )

                # Associate the request with its conversation
                st.session_state.pending_requests[chat_id] = future

                # Refresh the interface
                st.rerun()

