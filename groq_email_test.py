import streamlit as st
from groq import Groq

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="AI Email Generator",
    page_icon="📧",
    layout="wide",
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>
.main {
    padding-top: 1rem;
}

.email-card {
    background-color: #f8f9fa;
    padding: 20px;
    border-radius: 12px;
    margin-bottom: 15px;
    border-left: 5px solid #0068c9;
    white-space: pre-wrap; /* Preserves formatting and line breaks */
}

.footer {
    text-align: center;
    padding-top: 30px;
    color: gray;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("📧 AI Email Generator")
st.markdown(
    """
Generate perfectly crafted emails using **Groq + Llama 3**.

Perfect for:
- Client Introductions
- Follow-ups
- Marketing Newsletters
- Internal Team Updates
"""
)

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.header("⚙️ Settings")

api_key = st.sidebar.text_input(
    "Groq API Key",
    type="password",
    help="Enter your Groq API Key to authenticate.",
)

model = st.sidebar.selectbox(
    "Model",
    [
        "llama-3.1-8b-instant",
        "llama-3.3-70b-versatile"
    ]
)

num_emails = st.sidebar.slider(
    "Number of Variations",
    min_value=1,
    max_value=5,
    value=1
)

temperature = st.sidebar.slider(
    "Creativity (Temperature)",
    min_value=0.1,
    max_value=1.0,
    value=0.7,
    step=0.1
)

# --------------------------------------------------
# INPUTS
# --------------------------------------------------

col1, col2 = st.columns([2, 1])

with col1:
    email_description = st.text_area(
        "📝 What is this email about?",
        height=150,
        placeholder="""Example:
An email to a potential client introducing our new product line and inviting them to a webinar next Thursday.
"""
    )

with col2:
    tone = st.selectbox(
        "🗣️ Select Tone",
        [
            "Formal",
            "Informal"
        ],
        help="Formal is best for corporate clients. Informal is better for casual newsletters or internal teams."
    )

# --------------------------------------------------
# GENERATION FUNCTION
# --------------------------------------------------

def generate_emails(client, email_description, n, tone, model, temperature):
    prompt = f"""You are an Expert Email Copywriter.

Generate {1} distinct email(s) for the following context:
{email_description}

Tone: {tone}
Rules:
- Include a compelling Subject Line for each email.
- Ensure the tone strictly matches: {tone}.
"""

    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=temperature,
        max_tokens=1024,
    )

    return response.choices[0].message.content

# --------------------------------------------------
# GENERATE BUTTON
# --------------------------------------------------

if st.button("🚀 Generate Emails", use_container_width=True):

    if not api_key:
        st.error("Please enter your Groq API Key in the sidebar.")
        st.stop()

    if not email_description.strip():
        st.error("Please describe what the email should be about.")
        st.stop()

    try:
        # Use the Streamlit sidebar input for the API key, NOT a hardcoded string
        client = Groq(api_key=api_key)

        with st.spinner("Drafting your emails..."):

            result = generate_emails(
                client=client,
                email_description=email_description,
                n=num_emails,
                tone=tone,
                model=model,
                temperature=temperature
            )

        st.success("Emails Generated Successfully!")

        # Display the result inside a styled card
        st.subheader("✨ Generated Drafts")
        st.markdown(
            f"""
            <div class="email-card">
            {result}
            </div>
            """,
            unsafe_allow_html=True
        )

        st.subheader("📋 Copy All")
        st.code(result)

    except Exception as e:
        st.error(f"Error: {str(e)}")

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("---")
st.markdown("""
<div class="footer">
Built with ❤️ using Streamlit & Groq
</div>
""", unsafe_allow_html=True)