
import streamlit as app
from ddgs import DDGS

app.set_page_config(
    page_title="SIMPLE DEFINITIONS AI",
    page_icon="⚙️"
)

app.markdown("""
<style>
#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

header {
    visibility: hidden;
}
[data-testid="manage-app-button"] {
    display: none !important;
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
