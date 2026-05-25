import streamlit as st
import requests
import os

API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000")

st.set_page_config(page_title="Banking AI Agent", page_icon="🏦")
st.title("🏦 Banking AI Agent")

# Health check
try:
    health = requests.get(f"{API_BASE_URL}/health", timeout=5)
    if health.status_code == 200:
        st.success("✅ System is online")
    else:
        st.error("❌ System offline")
except:
    st.error("❌ Cannot connect to backend")

st.divider()

user_message = st.text_area(
    "Enter your message:",
    placeholder="e.g. I want to check my account balance",
    height=100
)

if st.button("Send", type="primary"):
    if not user_message.strip():
        st.warning("Please enter a message.")
    else:
        with st.spinner("Processing..."):
            try:
                response = requests.post(
                    f"{API_BASE_URL}/run-agent",
                    json={"message": user_message},
                    timeout=120
                )
                response.raise_for_status()
                data = response.json()

                st.subheader("📊 Analysis Results")
                col1, col2, col3 = st.columns(3)
                col1.metric("Intent", data["intent"])
                col2.metric("Confidence", f"{data['confidence']:.0%}")
                col3.metric("Priority", data["priority"])

                st.subheader("📋 Policy")
                st.info(data["policy"])

                st.subheader("💬 Draft Reply")
                st.success(data["draft_reply"])

                if data.get("missing_info"):
                    st.subheader("⚠️ Missing Information")
                    st.warning(data["missing_info"])

                st.subheader("➡️ Next Action")
                st.write(data["next_action"])

            except Exception as e:
                st.error(f"Error: {e}")