import streamlit as st
from openai import OpenAI

# -------------------- Page setup --------------------
st.set_page_config(
    page_title="NexaAI | Generative AI Studio",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded",
)

# -------------------- Styling --------------------
st.markdown(
    """
    <style>
    .stApp { background: #0b1020; color: #eef2ff; }
    [data-testid="stSidebar"] { background: #111a30; }
    .hero {
        padding: 1.5rem 1.7rem; border-radius: 18px;
        background: linear-gradient(120deg, #172554 0%, #312e81 55%, #581c87 100%);
        border: 1px solid rgba(255,255,255,.12); margin-bottom: 1.2rem;
    }
    .hero h1 { color: white; margin: 0; font-size: 2.5rem; }
    .hero p { color: #dbeafe; margin: .45rem 0 0 0; }
    .small-muted { color: #a5b4fc; font-size: .9rem; }
    div[data-testid="stMetric"] {
        background: #121c33; padding: 1rem; border-radius: 14px;
        border: 1px solid rgba(148,163,184,.18);
    }
    .stButton button[kind="primary"] {
        background: linear-gradient(90deg, #6366f1, #9333ea);
        border: 0; color: white;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# -------------------- Secrets / configuration --------------------
api_key = st.secrets.get("OPENAI_API_KEY", "")
model = st.secrets.get("OPENAI_MODEL", "gpt-4.1-mini")

# -------------------- App header --------------------
st.markdown(
    """
    <div class="hero">
      <div class="small-muted">YOUR GENERATIVE AI WORKSPACE</div>
      <h1>✦ NexaAI</h1>
      <p>Think smarter. Create faster. Turn your ideas into useful work.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# -------------------- Sidebar --------------------
with st.sidebar:
    st.markdown("## ✦ NexaAI")
    st.caption("Generative AI Studio")
    selected_tool = st.radio(
        "Choose a workspace",
        [
            "AI Chat",
            "Content Creator",
            "Email Writer",
            "Text Summarizer",
            "Code Assistant",
            "Business Idea Generator",
            "Report Generator",
            "Translator",
        ],
    )
    st.divider()
    st.caption("Powered by OpenAI")
    st.caption("Your API key is stored in Streamlit Secrets.")

# -------------------- Helpers --------------------
def get_client():
    if not api_key:
        st.error(
            "The OpenAI API key is not configured yet. "
            "In Streamlit Cloud, open your app's Settings → Secrets "
            "and add OPENAI_API_KEY."
        )
        return None
    return OpenAI(api_key=api_key)


def generate_text(instructions: str, user_prompt: str) -> str:
    client = get_client()
    if client is None:
        return ""
    result = client.responses.create(
        model=model,
        instructions=instructions,
        input=user_prompt,
    )
    return result.output_text or "The model returned an empty response."


def show_result(result: str, filename: str = "NexaAI_result.txt"):
    if result:
        st.markdown("### Generated result")
        st.markdown(result)
        st.download_button(
            "⬇ Download result",
            data=result,
            file_name=filename,
            mime="text/plain",
        )


# -------------------- AI Chat --------------------
if selected_tool == "AI Chat":
    st.subheader("AI Chat Assistant")
    st.write("Ask a question, brainstorm an idea, or get help with a task.")
    if "chat_messages" not in st.session_state:
        st.session_state.chat_messages = []

    col_a, col_b = st.columns([5, 1])
    with col_b:
        if st.button("Clear chat"):
            st.session_state.chat_messages = []
            st.rerun()

    for message in st.session_state.chat_messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    prompt = st.chat_input("Message NexaAI...")
    if prompt:
        st.session_state.chat_messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        client = get_client()
        if client:
            try:
                with st.chat_message("assistant"):
                    with st.spinner("NexaAI is thinking..."):
                        # Send recent conversation turns for context.
                        recent = st.session_state.chat_messages[-12:]
                        conversation = "\n".join(
                            f'{m["role"].capitalize()}: {m["content"]}'
                            for m in recent
                        )
                        response = client.responses.create(
                            model=model,
                            instructions=(
                                "You are NexaAI, a clear, practical and responsible "
                                "AI assistant. Give helpful, well-organized answers."
                            ),
                            input=conversation,
                        )
                        answer = response.output_text or "I could not generate a response."
                        st.markdown(answer)
                st.session_state.chat_messages.append(
                    {"role": "assistant", "content": answer}
                )
            except Exception:
                st.error("Sorry, the request failed. Check your API setup and try again.")

# -------------------- Content tools --------------------
else:
    tool_settings = {
        "Content Creator": {
            "title": "Content Creator",
            "description": "Create clear, engaging content for your chosen purpose.",
            "label": "What content do you want to create?",
            "placeholder": "Example: Write a LinkedIn post announcing a new technology project...",
            "instructions": (
                "You are a professional content writer. Create original, useful, "
                "well-structured content. Match the requested audience and tone."
            ),
            "button": "Generate content",
        },
        "Email Writer": {
            "title": "Professional Email Writer",
            "description": "Draft polished emails for academic or professional situations.",
            "label": "Describe the email you need",
            "placeholder": "Example: Write an email to request a project meeting next week...",
            "instructions": (
                "You are a professional email-writing assistant. Include a suitable "
                "subject line and a polite, concise email body. Do not invent names "
                "or facts that the user has not provided; use clear placeholders."
            ),
            "button": "Write email",
        },
        "Text Summarizer": {
            "title": "Text Summarizer",
            "description": "Turn long text into concise summaries and key takeaways.",
            "label": "Paste the text to summarize",
            "placeholder": "Paste your article, notes, or other text here...",
            "instructions": (
                "Summarize the supplied text accurately. Provide a short overview "
                "and key points. Do not add facts that are not in the source text."
            ),
            "button": "Summarize text",
        },
        "Code Assistant": {
            "title": "Code Assistant",
            "description": "Understand programming concepts and get code examples.",
            "label": "Describe your coding task",
            "placeholder": "Example: Explain Python loops with a simple example...",
            "instructions": (
                "You are a patient programming tutor. Explain the approach, provide "
                "readable code when appropriate, and mention assumptions. Encourage "
                "safe, maintainable coding practices."
            ),
            "button": "Ask code assistant",
        },
        "Business Idea Generator": {
            "title": "Business Idea Generator",
            "description": "Explore business concepts, target customers, and value propositions.",
            "label": "Describe your interests or market",
            "placeholder": "Example: Suggest digital business ideas for small retailers...",
            "instructions": (
                "Generate practical business ideas. For each idea include the problem, "
                "target customer, proposed solution, and a simple first validation step. "
                "Do not promise financial success."
            ),
            "button": "Generate ideas",
        },
        "Report Generator": {
            "title": "Professional Report Generator",
            "description": "Create structured reports from the details you provide.",
            "label": "Describe your report",
            "placeholder": "Example: Prepare a project progress report covering goals, work completed, challenges and next steps...",
            "instructions": (
                "Create a professional report with a title, introduction, clear "
                "headings, findings or progress, and next steps. Do not invent data. "
                "Use placeholders where details are missing."
            ),
            "button": "Generate report",
        },
        "Translator": {
            "title": "Translation Assistant",
            "description": "Translate text while keeping its meaning and tone.",
            "label": "Enter text and target language",
            "placeholder": "Example: Translate the following paragraph into Urdu: ...",
            "instructions": (
                "Translate the supplied text into the requested target language. "
                "Preserve meaning and tone. If no target language is specified, ask "
                "which language the user wants."
            ),
            "button": "Translate",
        },
    }

    settings = tool_settings[selected_tool]
    st.subheader(settings["title"])
    st.write(settings["description"])

    with st.form("generation_form"):
        user_prompt = st.text_area(
            settings["label"],
            placeholder=settings["placeholder"],
            height=190,
        )
        extra_detail = st.text_input(
            "Optional tone or format",
            placeholder="Example: concise, formal, beginner-friendly",
        )
        submitted = st.form_submit_button(settings["button"], type="primary")

    if submitted:
        if not user_prompt.strip():
            st.warning("Please enter some information first.")
        else:
            final_prompt = user_prompt.strip()
            if extra_detail.strip():
                final_prompt += f"\n\nAdditional preference: {extra_detail.strip()}"
            try:
                with st.spinner("NexaAI is generating your result..."):
                    output = generate_text(settings["instructions"], final_prompt)
                show_result(output, f"NexaAI_{selected_tool.lower().replace(' ', '_')}.txt")
            except Exception:
                st.error(
                    "The request could not be completed. Please check your API key, "
                    "model access, API billing and internet connection, then try again."
                )

st.divider()
st.caption(
    "NexaAI is an AI productivity tool. Review generated content for accuracy "
    "before relying on or sharing it."
)
