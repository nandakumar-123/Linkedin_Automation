import streamlit as st
import os
import requests
import json
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage

# --- PAGE CONFIG ---
st.set_page_config(page_title="LinkedIn AI Automator", page_icon="🚀", layout="wide")

# --- LOAD ENV ---
load_dotenv()
CEREBRAS_API_KEY = os.getenv("CEREBRAS_API_KEY")
LINKEDIN_ACCESS_TOKEN = os.getenv("LINKEDIN_ACCESS_TOKEN")
LINKEDIN_AUTHOR_URN = os.getenv("LINKEDIN_AUTHOR_URN")

# --- STYLING: "Perfect" Professional White UI ---
st.markdown("""
<style>
    /* Clean White Background */
    .main {
        background-color: #ffffff !important;
    }
    .stApp {
        background-color: #ffffff !important;
    }
    
    /* Typography */
    .stApp, p, span, label {
        color: #1e293b !important;
        font-family: 'Segoe UI', system-ui, -apple-system, sans-serif !important;
    }
    
    h1, h2, h3 {
        color: #0f172a !important;
        font-weight: 700 !important;
    }

    /* Container Spacing */
    .workspace-container {
        border: 1px solid #e2e8f0;
        border-radius: 12px;
        padding: 2rem;
        background: #f8fafc;
        min-height: 500px;
    }

    /* Professional LinkedIn Blue Primary Button */
    .stButton>button {
        background-color: #0a66c2 !important; /* LinkedIn Blue */
        color: white !important;
        border: none !important;
        border-radius: 20px !important;
        padding: 0.6rem 1.5rem !important;
        font-weight: 600 !important;
        font-size: 0.95rem !important;
        width: 100% !important;
        transition: background-color 0.2s ease !important;
    }
    
    .stButton>button:hover {
        background-color: #004182 !important;
    }

    /* Secondary Clear Button */
    [data-testid="stBaseButton-secondary"] {
        background: transparent !important;
        border: 1px solid #cbd5e1 !important;
        color: #64748b !important;
    }

    /* Editor Text Area */
    .stTextArea textarea {
        background-color: #ffffff !important;
        color: #1e293b !important;
        border: 1px solid #cbd5e1 !important;
        border-radius: 8px !important;
        font-size: 1rem !important;
        line-height: 1.5 !important;
    }
    
    .stTextArea textarea:focus {
        border-color: #0a66c2 !important;
    }

    /* Inputs */
    .stTextInput input {
        background-color: #ffffff !important;
        border: 1px solid #cbd5e1 !important;
        border-radius: 8px !important;
    }

    /* AI Draft Box */
    .stInfo {
        background-color: #f1f5f9 !important;
        border: 1px solid #e2e8f0 !important;
        color: #334155 !important;
        border-radius: 8px !important;
    }
</style>
""", unsafe_allow_html=True)

# --- LOGIC: LinkedIn Tool ---
def post_to_linkedin(text: str):
    """Post a status update to LinkedIn."""
    url = "https://api.linkedin.com/v2/ugcPosts"
    headers = {
        "Authorization": f"Bearer {LINKEDIN_ACCESS_TOKEN}",
        "Content-Type": "application/json",
        "X-Restli-Protocol-Version": "2.0.0"
    }
    payload = {
        "author": LINKEDIN_AUTHOR_URN,
        "lifecycleState": "PUBLISHED",
        "specificContent": {
            "com.linkedin.ugc.ShareContent": {
                "shareCommentary": {"text": text},
                "shareMediaCategory": "NONE"
            }
        },
        "visibility": {"com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"}
    }
    try:
        response = requests.post(url, headers=headers, data=json.dumps(payload))
        if response.status_code in [200, 201]:
            return True, "✅ Successfully shared on LinkedIn!"
        else:
            return False, f"⚠️ LinkedIn Error ({response.status_code}): {response.text}"
    except Exception as e:
        return False, f"❌ Error: {str(e)}"

# --- LOGIC: Session State ---
if "ai_response" not in st.session_state:
    st.session_state.ai_response = ""
if "post_content" not in st.session_state:
    st.session_state.post_content = ""

# --- UI: Sidebar (Cleaned) ---
# We keep the sidebar empty as per user request to remove headers and version info.
with st.sidebar:
    st.empty()

# --- UI: Header ---
st.title("🚀 LinkedIn content creator")
st.write("Generate ideas with AI and publish directly to your feed.")
st.divider()

# --- UI: Main Sidebar Workspaces ---
col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.subheader("🤖 AI Assistant")
    st.write("Need some inspiration? Let AI draft it for you.")
    
    ai_topic = st.text_input("What's on your mind?", placeholder="e.g. Benefits of automation...")
    
    if st.button("✨ Generate Draft"):
        if ai_topic:
            with st.spinner("AI is thinking..."):
                llm = ChatOpenAI(
                    base_url="https://api.cerebras.ai/v1",
                    api_key=CEREBRAS_API_KEY,
                    model="llama3.1-8b"
                )
                full_prompt = f"Help me write a professional LinkedIn post about: {ai_topic}."
                response = llm.invoke([HumanMessage(content=full_prompt)])
                st.session_state.ai_response = response.content
        else:
            st.warning("Please enter a topic.")
    
    if st.session_state.ai_response:
        st.markdown("### 💡 AI Suggestion")
        st.info(st.session_state.ai_response)
        
        if st.button("📥 Import to Editor"):
            st.session_state.post_content = st.session_state.ai_response
            st.session_state.ai_response = ""
            st.rerun()

with col2:
    st.subheader("🖋 Final Editor")
    st.write("Refine your post and get ready to share.")
    
    # Editor Text Area
    editor_text = st.text_area(
        "Post content:",
        value=st.session_state.post_content,
        height=350,
        placeholder="Craft your story here..."
    )
    st.session_state.post_content = editor_text
    
    # Action Buttons
    if st.button("🚀 Share on LinkedIn"):
        if not st.session_state.post_content:
            st.warning("Your editor is empty! Generate a draft or type something first.")
        else:
            with st.spinner("Publishing..."):
                success, msg = post_to_linkedin(st.session_state.post_content)
                if success:
                    st.success(msg)
                else:
                    st.error(msg)
                    
    if st.button("🗑 Reset Workspace", type="secondary"):
        st.session_state.post_content = ""
        st.session_state.ai_response = ""
        st.rerun()

# --- FOOTER ---
st.divider()
st.caption("Simplified LinkedIn AI | Zero Friction Content Creation")
