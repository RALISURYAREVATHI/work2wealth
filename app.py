
import streamlit as st

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Work2Wealth | EPF & NPS Guide",
    page_icon="💼",
    layout="wide"
)

# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
.stApp {
    background-color: #F5F8FC;
}

.main-title {
    font-size: 42px;
    font-weight: 800;
    color: #12345A;
}

.subtitle {
    font-size: 19px;
    color: #52677D;
}

.hero {
    background: linear-gradient(120deg, #12345A, #176B87);
    padding: 35px;
    border-radius: 18px;
    color: white;
}

.hero h1 {
    color: white;
    font-size: 38px;
}

.hero p {
    color: #E5F2FA;
    font-size: 18px;
}

div[data-testid="stMetric"] {
    background: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #E1E8F0;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR NAVIGATION ----------------

st.sidebar.title("💼 Work2Wealth")
st.sidebar.caption("Understand Your Benefits. Build Your Future.")

page = st.sidebar.radio(
    "Explore",
    [
        "Home",
        "Understanding EPF",
        "Understanding NPS",
        "EPF vs NPS",
        "Retirement Calculator",
        "Ask Work2Wealth"
    ],
    key="page"
)
st.sidebar.divider()
st.sidebar.caption("Financial education made simple.")

# ---------------- HOME PAGE ----------------

if page == "Home":

    st.markdown("""
    <div class="hero">
        <h1>Welcome to Work2Wealth</h1>
        <p>New to your job? Confused about EPF and NPS?</p>
        <p>Learn about your retirement benefits in simple language
        and understand your financial future.</p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    st.markdown(
        '<p class="main-title">Start Learning</p>',
        unsafe_allow_html=True
    )


    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### 🏦 EPF")
        st.write("Understand the Employees' Provident Fund.")
        st.button(
            "Explore EPF",
            use_container_width=True,
            on_click=lambda: st.session_state.update(
                {"page": "Understanding EPF"}
            )
        )

    with col2:
        st.markdown("### 📈 NPS")
        st.write("Learn about the National Pension System.")
        st.button(
            "Explore NPS",
            use_container_width=True,
            on_click=lambda: st.session_state.update(
                {"page": "Understanding NPS"}
            )
        )

    with col3:
        st.markdown("### ⚖️ Compare")
        st.write("Understand the differences between EPF and NPS.")
        st.button(
            "Compare options",
            use_container_width=True,
            on_click=lambda: st.session_state.update(
                {"page": "EPF vs NPS"}
            )
        )


    st.divider()

    st.markdown("### Why Work2Wealth?")

    st.write(
        "Our goal is to make workplace retirement benefits "
        "easier to understand for every new employee."
    )

    st.info(
        "Learn first. Understand your options. "
        "Make informed financial decisions."
    )

# ---------------- EPF PAGE ----------------

elif page == "Understanding EPF":

    st.title("🏦 Understanding EPF")

    st.write(
        "Learn about the Employees' Provident Fund, "
        "its purpose, contributions and important features."
    )

    st.info("EPF learning content will be developed in our next stage.")

# ---------------- NPS PAGE ----------------

elif page == "Understanding NPS":

    st.title("📈 Understanding NPS")

    st.write(
        "Explore the National Pension System and understand "
        "how it works as a retirement savings framework."
    )

    st.info("NPS learning content will be developed in our next stage.")

# ---------------- COMPARISON PAGE ----------------

elif page == "EPF vs NPS":

    st.title("⚖️ EPF vs NPS")

    st.write(
        "Understand the features and differences between "
        "these two retirement-related systems."
    )

    st.info("Our comparison table will be added in the next stage.")

# ---------------- CALCULATOR PAGE ----------------

elif page == "Retirement Calculator":

    st.title("🧮 Retirement Savings Calculator")

    st.write(
        "Explore illustrative retirement savings estimates "
        "using your own assumptions."
    )

    st.info("The calculator will be developed and tested in a later stage.")

# ---------------- AI ASSISTANT PAGE ----------------

elif page == "Ask Work2Wealth":

    st.title("🤖 Ask Work2Wealth")

    st.write(
        "Have questions about EPF or NPS? "
        "Our educational assistant will help explain the basics."
    )

    st.info("AI assistant integration will be added after the core website.")

# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "© 2026 Work2Wealth | Financial Education for Everyone"
)

st.caption(
    "Educational information only. This platform does not provide "
    "personalised financial, investment or tax advice."
)
