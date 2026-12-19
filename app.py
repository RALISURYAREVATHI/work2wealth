
import streamlit as st
import importlib.metadata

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
    st.subheader("Your first step towards understanding retirement savings")

    st.write("""
    The Employees' Provident Fund (EPF) is a retirement savings
    scheme administered by the Employees' Provident Fund
    Organisation (EPFO), Government of India.

    Both eligible employees and employers contribute towards
    the fund according to applicable rules.
    """)

    st.divider()

    st.header("1. What is EPF?")

    st.write("""
    EPF helps eligible salaried employees build savings during
    their working years. Contributions accumulate in their
    provident fund account, and interest is credited according
    to the applicable notified rate.
    """)

    st.header("2. How does EPF work?")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 👨‍💼 Employee contribution")
        st.write("""
        The standard employee contribution is generally
        12% of eligible wages.
        """)

    with col2:
        st.markdown("### 🏢 Employer contribution")
        st.write("""
        The employer generally contributes 12% of eligible
        wages. A portion is allocated to EPS (Employees'
        Pension Scheme), subject to applicable rules.
        """)

    st.info(
        "The contribution rate and allocation can vary for "
        "certain establishments and employees. Actual payroll "
        "contributions depend on applicable EPFO rules."
    )

    st.header("3. Important EPF terms")

    with st.expander("What is EPFO?"):
        st.write("""
        EPFO stands for Employees' Provident Fund Organisation.
        It administers the provident fund, pension and insurance
        schemes under its responsibility.
        """)

    with st.expander("What is UAN?"):
        st.write("""
        UAN means Universal Account Number. It is a unique
        identification number that helps members manage their
        provident fund accounts across eligible employment changes.
        """)

    with st.expander("What is EPS?"):
        st.write("""
        EPS means Employees' Pension Scheme. It provides
        pension-related benefits to eligible members under
        applicable conditions.
        """)

    with st.expander("What is EPF interest?"):
        st.write("""
        EPF interest is credited according to the rate notified
        by the Government for the relevant financial year.
        Rates can change, so check official announcements.
        """)

    st.header("4. How can you check your EPF balance?")

    st.write("""
    Members can access their EPF passbook through the official
    EPFO member passbook portal using their credentials.
    """)

    st.link_button(
        "Open EPFO Member Passbook",
        "https://passbook.epfindia.gov.in/"
    )

    st.link_button(
        "Visit Official EPFO Website",
        "https://www.epfindia.gov.in/"
    )
    
    st.header("5. Additional things every EPF member should know")

    with st.expander("1. How does EPF withdrawal work?"):
        st.write("""
        EPF members may withdraw their accumulated savings
        under eligible conditions.

        Withdrawal may be permitted for certain purposes,
        including retirement, unemployment and specified
        financial needs, subject to EPFO rules.

        The amount and eligibility depend on the reason
        for withdrawal and applicable conditions.
        """)

    with st.expander("2. What happens when you change jobs?"):
        st.write("""
        When an employee changes jobs, their existing EPF
        balance can generally be transferred to the new
        employer-linked PF account.

        Keeping your UAN active and completing the required
        transfer process helps maintain continuity of your
        EPF savings and eligible service history.
        """)

    with st.expander("3. Why is EPF nomination important?"):
        st.write("""
        Nomination helps identify the eligible nominee who
        may receive EPF-related benefits in the event of
        the member's death, subject to applicable rules.

        Members should review and update their nomination
        details through the official EPFO member portal.
        """)


    st.header("6. Remember")

    st.success("""
    Understand your contributions, keep your UAN details safe,
    review your passbook and check official EPFO updates.
    """)

    st.caption(
        "Source: Employees' Provident Fund Organisation (EPFO), "
        "Government of India. Educational information only."
    )

# ---------------- NPS PAGE ----------------


elif page == "Understanding NPS":

    st.title("📈 Understanding NPS")
    st.subheader("Learn how the National Pension System works")

    st.write("""
    The National Pension System (NPS) is a defined-contribution
    retirement savings system regulated by the Pension Fund
    Regulatory and Development Authority (PFRDA).

    Subscribers contribute money to their pension accounts.
    Their contributions are invested in financial markets, and
    returns depend on investment performance.
    """)

    st.divider()

    st.header("1. What is NPS?")

    st.write("""
    NPS helps individuals save for retirement during their
    working years. The accumulated amount depends on contributions,
    investment performance and applicable charges.
    """)

    st.header("2. Who can join NPS?")

    st.write("""
    NPS offers different models, including Government,
    Corporate and All Citizen models. Eligibility depends
    on the applicable scheme rules.
    """)

    st.header("3. Types of NPS accounts")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 🏦 Tier I Account")
        st.write("""
        - Main retirement account.
        - Withdrawals are subject to applicable rules.
        - Certain tax benefits may be available.
        """)

    with col2:
        st.markdown("### 💳 Tier II Account")
        st.write("""
        - Optional investment account.
        - Generally requires an active Tier I account.
        - Offers more flexible withdrawals.
        - Tax treatment differs from Tier I.
        """)

    st.info(
        "Account eligibility, tax benefits and withdrawal "
        "conditions depend on applicable NPS rules."
    )

    st.header("4. How does NPS investment work?")

    st.write("""
    Contributions are invested through a selected pension
    fund and investment pattern.

    Investments may include:
    - Equity
    - Corporate debt
    - Government securities
    """)

    st.warning(
        "NPS returns are market-linked. They are not guaranteed, "
        "and investment values can rise or fall."
    )



    st.header("5. What happens at retirement?")

    st.write("""
    At retirement or exit, subscribers receive benefits
    according to the applicable NPS withdrawal rules.

    Depending on the subscriber category and exit conditions,
    part of the accumulated pension wealth may be used to
    purchase an annuity that can provide regular income.
    """)

    st.header("6. Important NPS terms")

    with st.expander("What is PFRDA?"):
        st.write("""
        PFRDA means Pension Fund Regulatory and Development
        Authority. It regulates and supervises NPS.
        """)

    with st.expander("What is PRAN?"):
        st.write("""
        PRAN means Permanent Retirement Account Number.
        It is the unique identification number associated
        with an NPS subscriber's account.
        """)

    with st.expander("What is an annuity?"):
        st.write("""
        An annuity is a financial product that can provide
        regular income according to its terms.
        """)

    with st.expander("Are NPS returns guaranteed?"):
        st.write("""
        No. NPS investments are market-linked and returns
        are not guaranteed.
        """)

    st.header("7. Official NPS resources")

    st.link_button(
        "Visit PFRDA Official Website",
        "https://www.pfrda.org.in/"
    )

    st.header("8. More things every NPS subscriber should know")

    with st.expander("1. What are Active Choice and Auto Choice?"):
        st.write("""
        NPS offers different investment approaches.

        Active Choice allows subscribers to choose how their
        contributions are allocated among permitted asset classes,
        subject to applicable limits.

        Auto Choice uses a life-cycle-based approach to adjust
        asset allocation according to the subscriber's age
        and selected option.
        """)

    with st.expander("2. What is a Pension Fund Manager?"):
        st.write("""
        A Pension Fund Manager is an entity registered with
        PFRDA to manage pension fund investments.

        NPS subscribers can select from eligible pension fund
        managers according to applicable NPS guidelines.

        Investment performance and charges may differ.
        """)

    with st.expander("3. Why is NPS nomination important?"):
        st.write("""
        Nomination helps identify the person or persons who
        may receive eligible NPS benefits if the subscriber
        passes away.

        Subscribers should keep nomination details updated
        through the authorised NPS service provider.
        """)


    st.success(
        "Understand account types, investment choices, risks "
        "and withdrawal rules before making decisions."
    )

    st.caption(
        "Source: Pension Fund Regulatory and Development Authority "
        "(PFRDA), Government of India. Educational information only."
    )



elif page == "EPF vs NPS":

    st.title("⚖️ EPF vs NPS")
    st.subheader("Understand the differences before making decisions")

    st.write("""
    EPF and NPS are retirement-related savings systems in India.
    Both help people prepare financially for their future,
    but they work differently.
    """)

    st.divider()

    st.header("EPF vs NPS: Quick Comparison")

    comparison = [
        {
            "Feature": "Full form",
            "EPF": "Employees' Provident Fund",
            "NPS": "National Pension System"
        },
        {
            "Feature": "Main purpose",
            "EPF": "Retirement savings for eligible employees",
            "NPS": "Long-term retirement savings and pension"
        },
        {
            "Feature": "Regulator",
            "EPF": "EPFO",
            "NPS": "PFRDA"
        },
        {
            "Feature": "Contributions",
            "EPF": "Generally employee and employer contributions",
            "NPS": "Individual and/or employer contributions, depending on the model"
        },
        {
            "Feature": "Investment",
            "EPF": "Interest is declared by the government",
            "NPS": "Invested in market-linked assets"
        },
        {
            "Feature": "Investment risk",
            "EPF": "Interest-bearing savings with applicable scheme protections",
            "NPS": "Returns can rise or fall with market performance"
        },
        {
            "Feature": "Withdrawals",
            "EPF": "Subject to EPF scheme rules",
            "NPS": "Subject to account type and NPS exit rules"
        },
        {
            "Feature": "Retirement benefit",
            "EPF": "Accumulated EPF balance and applicable pension benefits",
            "NPS": "Lump sum and annuity or other permitted payout options"
        },
        {
            "Feature": "Who can participate?",
            "EPF": "Employees covered under applicable EPF rules",
            "NPS": "Eligible individuals under different NPS models"
        }
    ]

    st.table(comparison)

    st.divider()

    st.header("Key Differences Explained")

    with st.expander("1. How does EPF work?"):
        st.write("""
        EPF is a retirement savings scheme for eligible employees.
        Both employee and employer generally contribute.
        Interest is credited according to applicable EPF rules.
        """)

    with st.expander("2. How does NPS work?"):
        st.write("""
        NPS is a defined-contribution retirement system.
        Contributions are invested in market-linked assets.
        The final value depends on contributions, investment
        performance and applicable charges.
        """)

    with st.expander("3. Are the returns guaranteed?"):
        st.write("""
        EPF earns interest at a rate declared for the relevant
        financial year.

        NPS returns are market-linked and are not guaranteed.
        """)

    with st.expander("4. Can money be withdrawn?"):
        st.write("""
        EPF withdrawals depend on applicable scheme rules.

        NPS Tier I withdrawals and exits follow PFRDA rules.
        Tier II accounts generally allow more flexible withdrawals.
        """)

    st.warning(
        "EPF and NPS have different rules, risks and benefits. "
        "Do not choose a retirement product based only on this table."
    )

    st.header("Official Resources")

    col1, col2 = st.columns(2)

    with col1:
        st.link_button(
            "Visit EPFO Website",
            "https://www.epfindia.gov.in/"
        )

    with col2:
        st.link_button(
            "Visit PFRDA Website",
            "https://www.pfrda.org.in/"
        )

    st.caption(
        "Sources: Employees' Provident Fund Organisation (EPFO) "
        "and Pension Fund Regulatory and Development Authority (PFRDA)."
    )

    st.info(
        "Educational information only. Rules, eligibility, tax "
        "treatment and withdrawal conditions may change. "
        "Check official sources before making decisions."
    )

# ---------------- CALCULATOR PAGE ----------------


elif page == "Retirement Calculator":

    st.title("🧮 Retirement Savings Calculator")

    st.subheader("Estimate your future retirement savings")

    st.write("""
    Enter your details to see how regular monthly savings
    may grow over time. This is an educational estimate,
    not a guaranteed return.
    """)

    st.divider()

    st.header("Enter Your Details")

    current_age = st.number_input(
        "Your current age",
        min_value=18,
        max_value=65,
        value=25,
        step=1
    )

    retirement_age = st.number_input(
        "Your expected retirement age",
        min_value=19,
        max_value=75,
        value=60,
        step=1
    )

    monthly_saving = st.number_input(
        "Monthly savings (₹)",
        min_value=0,
        max_value=10000000,
        value=5000,
        step=500
    )

    annual_return = st.number_input(
        "Expected annual return (%)",
        min_value=0.0,
        max_value=20.0,
        value=8.0,
        step=0.5
    )

    if retirement_age <= current_age:

        st.error(
            "Retirement age must be greater than your current age."
        )

    else:

        years = retirement_age - current_age
        months = years * 12

        monthly_rate = annual_return / 100 / 12

        total_invested = monthly_saving * months

        if monthly_rate == 0:
            future_value = total_invested

        else:
            future_value = (
                monthly_saving
                * ((1 + monthly_rate) ** months - 1)
                / monthly_rate
            )

        estimated_growth = future_value - total_invested

        st.divider()

        st.header("Your Retirement Estimate")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Total Amount Invested",
                f"₹{total_invested:,.0f}"
            )

        with col2:
            st.metric(
                "Estimated Investment Growth",
                f"₹{estimated_growth:,.0f}"
            )

        st.success(
            f"Estimated retirement savings: ₹{future_value:,.0f}"
        )

        st.write(
            f"Your money could grow over approximately {years} years."
        )

    st.warning(
        "This calculator uses an assumed monthly return and "
        "regular end-of-month contributions. Actual returns may "
        "vary. Taxes, inflation, fees and changes in contributions "
        "are not included."
    )

    st.caption(
        "Educational estimate only. This is not a guaranteed "
        "retirement benefit or personalised investment advice."
    )



# ---------------- AI ASSISTANT PAGE ----------------

elif page == "Ask Work2Wealth":

    st.title("🤖 Ask Work2Wealth")

    st.write(
        "Your AI-powered financial education assistant. "
        "Ask questions about EPF, NPS and retirement planning."
    )

    st.info(
        "Learn about financial concepts through simple explanations."
    )

    api_key = st.secrets.get("GEMINI_API_KEY", "")

    if not api_key:
        st.warning("Gemini API key is not configured.")

    else:
        try:
            import requests

            if "ww_chat_history" not in st.session_state:
                st.session_state.ww_chat_history = []

            # Display previous conversation
            for message in st.session_state.ww_chat_history:
                with st.chat_message(message["role"]):
                    st.markdown(message["content"])

            # Ask a new question
            user_question = st.chat_input(
                "Ask anything about EPF or NPS..."
            )

            if user_question:

                st.session_state.ww_chat_history.append({
                    "role": "user",
                    "content": user_question
                })

                with st.chat_message("user"):
                    st.markdown(user_question)

                conversation = "\n".join(
                    f"{'User' if m['role'] == 'user' else 'Assistant'}: {m['content']}"
                    for m in st.session_state.ww_chat_history

               
                )

                instructions = """
                You are Work2Wealth, a friendly financial education assistant for India.

                Explain EPF, NPS, retirement planning, savings,
                budgeting, compound interest and inflation.

                Use simple English and practical Indian examples.
                Never invent financial figures or guarantee returns.
                Do not provide personalised investment, tax or legal advice.
                If information may have changed, recommend checking official sources.

                If a question is unrelated to finance, politely explain
                that you specialise in financial education.

                Be helpful, accurate and respectful.
                """

                with st.chat_message("assistant"):
                    with st.spinner("Work2Wealth AI is thinking..."):

                        api_url = (
                            "https://generativelanguage.googleapis.com/v1beta/"
                            "models/gemini-3.8-flash:generateContent"
                        )

                        payload = {
                            "contents": [
                                {
                                    "parts": [
                                        {"text": instructions + conversation}
                                    ]
                                }
                            ]
                        }

                        api_response = requests.post(
                            api_url,
                            headers={
                                "x-goog-api-key": api_key,
                                "Content-Type": "application/json"
                            },
                            json=payload,
                            timeout=120
                        )

                        api_response.raise_for_status()
                        data = api_response.json()

                        answer = data["candidates"][0]["content"]["parts"][0]["text"]

                        st.markdown(answer)

                st.session_state.ww_chat_history.append({
                    "role": "assistant",
                    "content": answer
                })
        except Exception as e:
            st.error(
                f"Gemini Error: {type(e).__name__}: {e}"
            )

# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "© 2026 Work2Wealth | Financial Education for Everyone"
)

st.caption(
    "Educational information only. This platform does not provide "
    "personalised financial, investment or tax advice."
)

