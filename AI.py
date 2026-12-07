
import streamlit as app
from ddgs import DDGS

app.set_page_config(
    page_title="SIMPLE DEFINITIONS AI",
    page_icon="⚙️"
)


app.markdown("""
<style>

/* Hide Streamlit menu, header and footer */
#MainMenu,
footer,
header {
    display: none !important;
    visibility: hidden !important;
}

/* Hide toolbar */
[data-testid="stToolbar"] {
    display: none !important;
}

/* Hide Manage App button */
[data-testid="manage-app-button"] {
    display: none !important;
}

/* Hide Streamlit deployment branding */
.viewerBadge_container__1QSob {
    display: none !important;
}

/* Main background */
.stApp {
    background: linear-gradient(135deg, #101827, #172554);
}

/* Main content width */
.block-container {
    max-width: 850px;
    padding-top: 2rem;
}

/* Heading design */
.hero {
    text-align: center;
    padding: 25px 10px;
    border-radius: 20px;
    background: linear-gradient(120deg, #2563eb, #7c3aed);
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 36px;
    font-weight: 800;
    margin-bottom: 5px;
}

.hero p {
    font-size: 15px;
    color: #e0e7ff;
}

/* Chat bubbles */
[data-testid="stChatMessage"] {
    padding: 15px;
    border-radius: 16px;
    margin-bottom: 15px;
    border: 1px solid rgba(255,255,255,0.1);
    background: rgba(255,255,255,0.06);
}

/* Chat input */
[data-testid="stChatInput"] {
    border-radius: 20px;
}

/* Footer text */
.footer {
    text-align: center;
    color: #94a3b8;
    font-size: 13px;
    padding: 25px;
}

</style>
""", unsafe_allow_html=True)



def ai(q):
    try:
        results = DDGS().text(q, max_results=5)

        if results:
            return results[0].get("body", "No answer found!")

        return "No results found!"

    except Exception:
        return "Encountered Error, Please Ask Again!"


if "messages" not in app.session_state:
    app.session_state.messages = []


app.title("Simple Definitions AI")

for msg in app.session_state.messages:
    with app.chat_message(msg["role"]):
        app.markdown(msg["content"])


q = app.chat_input("Enter Your Question...")

if q:
    app.session_state.messages.append({
        "role": "🧑",
        "content": q
    })

    with app.chat_message("🧑"):
        app.markdown(q)

    with app.chat_message("⚙️"):
        with app.spinner("AI is thinking..."):
            ai_output = ai(q)

        app.markdown(ai_output)

    app.session_state.messages.append({
        "role": "⚙️",
        "content": ai_output
    })
