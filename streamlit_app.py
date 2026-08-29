import streamlit as st
from openai import OpenAI

# Show title and description.
st.title("💬 Chatbot for Solo Entrepreneurs")
st.write(
    "This is a simple chatbot designed to provide startup advice and guidance for solo entrepreneurs. "
    "To use this chatbot effectively, it's important to seek assistance from various organizations that support solo entrepreneurs. "
    "Here are some resources that you can explore for guidance and support:"
)
st.info("Government and Non-profit Organizations:")
st.write(
    "- [Korea SMEs and Startups Agency (KOSME)](https://www.sbc.or.kr/)\n"
    "- [Korea Institute for Advancement of Technology (KIAT)](https://www.kitech.re.kr/)\n"
)
st.info("University Programs and Entrepreneurship Centers:")
st.write(
    "- Check with your local university for entrepreneurship centers and programs that support solo entrepreneurs.\n"
)

# Ask user for their OpenAI API key and implement the chatbot functionality.
# The following code block can remain unchanged from the original code.
