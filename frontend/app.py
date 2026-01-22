import streamlit as st
import requests
import json

st.set_page_config(page_title="AI GitHub Issue Assistant", layout="centered")

st.title("🤖 AI-Powered GitHub Issue Assistant")
st.write("Analyze GitHub issues using a real LLM (Ollama + Mistral)")

repo_url = st.text_input(
    "GitHub Repository URL",
    placeholder="https://github.com/microsoft/vscode"
)

issue_number = st.number_input(
    "Issue Number",
    min_value=1,
    step=1
)

if st.button("Analyze Issue"):
    if not repo_url or not issue_number:
        st.error("Please provide both repository URL and issue number.")
    else:
        with st.spinner("Analyzing issue..."):
            try:
                response = requests.get(
                    "http://127.0.0.1:8000/analyze",
                    params={
                        "repo_url": repo_url,
                        "issue_number": issue_number
                    },
                    timeout=300
                )

                if response.status_code != 200:
                    st.error(response.json().get("detail", "Request failed"))
                else:
                    data = response.json()
                    st.success("Analysis complete!")

                    st.subheader("Summary")
                    st.write(data["summary"])

                    st.subheader("Type")
                    st.write(data["type"])

                    st.subheader("Priority Score")
                    st.write(data["priority_score"])

                    st.subheader("Suggested Labels")
                    for label in data.get("suggested_labels", []):
                        st.write(f"- {label}")

                    st.subheader("Potential Impact")
                    st.write(data["potential_impact"])

                    # ---- JSON FILE OUTPUT ----
                    json_bytes = json.dumps(data, indent=2).encode("utf-8")

                    st.download_button(
                        label="⬇️ Download JSON Output",
                        data=json_bytes,
                        file_name="issue_analysis.json",
                        mime="application/json"
                    )

            except Exception as e:
                st.error(str(e))
