import streamlit as st
from user import User
from attacker import Attacker

st.set_page_config(layout="wide")

# ---------- INIT ----------
if "users" not in st.session_state:
    st.session_state.users = {
        "Alice": User("Alice"),
        "Bob": User("Bob"),
        "Charlie": User("Charlie")
    }

    u = st.session_state.users

    # Establish keys (pairwise)
    for a in u:
        for b in u:
            if a != b:
                u[a].establish_key(u[b])

if "chat" not in st.session_state:
    st.session_state.chat = []

if "attack" not in st.session_state:
    st.session_state.attack = False

attacker = Attacker()

# ---------- UI ----------
st.title("💬 Secure Messenger (Diffie-Hellman + Encryption)")

col1, col2 = st.columns([3,1])

with col2:
    st.subheader("⚙️ Controls")

    sender = st.selectbox("Sender", ["Alice", "Bob", "Charlie"])
    receiver = st.selectbox("Receiver", ["Alice", "Bob", "Charlie"])

    msg = st.text_input("Type message")

    if st.button("📨 Send"):
        if sender != receiver and msg:

            s = st.session_state.users[sender]
            r = st.session_state.users[receiver]

            encrypted, signature = s.send(r, msg)

            # MITM simulation
            if st.session_state.attack:
                encrypted = attacker.intercept(encrypted)

            result = r.receive(s, encrypted, signature)

            st.session_state.chat.append({
                "sender": sender,
                "receiver": receiver,
                "text": result
            })

    if st.button("🧨 Toggle MITM Attack"):
        st.session_state.attack = not st.session_state.attack

    if st.session_state.attack:
        st.error("MITM Attack ON")
    else:
        st.success("Secure Channel")

# ---------- CHAT UI ----------
with col1:
    st.subheader("💬 Chat Window")

    for msg in st.session_state.chat:
        if msg["sender"] == sender:
            st.markdown(
                f"""
                <div style='text-align:right; margin:10px'>
                    <span style='background-color:#0084ff;color:white;
                    padding:10px;border-radius:10px'>
                    {msg["text"]}
                    </span><br>
                    <small>{msg["sender"]}</small>
                </div>
                """,
                unsafe_allow_html=True
            )
        else:
            st.markdown(
                f"""
                <div style='text-align:left; margin:10px'>
                    <span style='background-color:#e4e6eb;
                    padding:10px;border-radius:10px'>
                    {msg["text"]}
                    </span><br>
                    <small>{msg["sender"]}</small>
                </div>
                """,
                unsafe_allow_html=True
            )