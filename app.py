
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

def set_page(page_name):
    st.session_state["page"] = page_name

page = st.sidebar.radio(
    "Explore",
    [
        "Home",
        "Start Here",
        "Read My Payslip",
        "Help Me Decide",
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


# ---------------- START HERE PAGE ----------------

elif page == "Start Here":

    st.title("🌟 Start Your Financial Journey")
    st.subheader("New employee? Let's understand your salary and retirement benefits.")

    st.write("""
    Starting your first job brings many questions.
    Don't worry! Work2Wealth will help you understand
    your salary deductions, EPF, NPS and retirement savings.
    """)

    st.divider()

    st.header("Your learning journey")

    st.markdown("### 1. 🏦 Understand EPF")
    st.write("Learn how you and your employer contribute to your EPF account.")

    if st.button(
        "Learn about EPF",
        use_container_width=True,
        on_click=set_page,
        args=("Understanding EPF",)
    ):
        pass

    st.markdown("### 2. 📈 Understand NPS")
    st.write("Discover how NPS works and how it differs from EPF.")

    if st.button(
        "Learn about NPS",
        use_container_width=True,
        on_click=set_page,
        args=("Understanding NPS",)
    ):
        pass

    st.markdown("### 3. 🧾 Understand your payslip")
    st.write("Find out how much is deducted from your salary.")

    if st.button(
        "Read my payslip",
        use_container_width=True,
        on_click=set_page,
        args=("Read My Payslip",)
    ):
        pass

    st.markdown("### 4. 🧮 Explore retirement savings")
    st.write("Estimate how your savings may grow over time.")

    if st.button(
        "Try retirement calculator",
        use_container_width=True,
        on_click=set_page,
        args=("Retirement Calculator",)
    ):
        pass

# ---------------- READ MY PAYSLIP PAGE ----------------

# ---------------- READ MY PAYSLIP PAGE ----------------

elif page == "Read My Payslip":

    st.title("🧾 Read My Payslip")
    st.write("Understand your monthly EPF contributions in simple numbers.")

    st.info(
        "Enter your monthly Basic Salary + Dearness Allowance (DA), "
        "not your full gross salary. This is an estimate using the "
        "₹25,000 statutory wage ceiling and standard contribution rates."
    )

    pf_wages = st.number_input(
        "Monthly Basic Salary + DA (₹)",
        min_value=0,
        value=20000,
        step=1000
    )

    if pf_wages > 0:

        contribution_wages = min(pf_wages, 25000)

        employee_epf = contribution_wages * 0.12
        employer_total = contribution_wages * 0.12
        employer_eps = contribution_wages * 0.0833
        employer_epf = employer_total - employer_eps

        st.divider()
        st.subheader("Your estimated monthly contributions")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Your EPF deduction", f"₹{employee_epf:,.0f}")

        with col2:
            st.metric("Employer contribution", f"₹{employer_total:,.0f}")

        st.write("### Employer contribution breakdown")

        st.write(f"**Employer's EPF share:** ₹{employer_epf:,.0f}")
        st.write(f"**Employer's EPS share:** ₹{employer_eps:,.0f}")

        st.success(
            f"Estimated monthly amount credited to your EPF account: "
            f"₹{employee_epf + employer_epf:,.0f}"
        )

        st.caption(
            "Illustrative calculation only. Actual payroll contributions "
            "can differ based on membership, eligibility, employer policy "
            "and applicable EPFO rules. EPS is a pension contribution, "
            "not part of your withdrawable EPF balance."
        )

    else:
        st.warning("Please enter a salary amount greater than zero.")

# ---------------- HELP ME DECIDE PAGE ----------------

elif page == "Help Me Decide":

    st.title("🤔 Help Me Decide")
    st.subheader("Understand your EPF and NPS options")

    st.write(
        "Answer these simple questions to understand which retirement "
        "benefits may be relevant to your situation."
    )

    st.info(
        "This is an educational guide, not personalised investment, "
        "tax or financial advice."
    )

    age = st.number_input(
        "1. What is your age?",
        min_value=18,
        max_value=70,
        value=25,
        step=1
    )

    salary = st.number_input(
        "2. What is your monthly Basic Salary + DA (₹)?",
        min_value=0,
        value=25000,
        step=1000
    )

    employment = st.selectbox(
        "3. What type of employment do you have?",
        [
            "Private sector employee",
            "Central government employee",
            "State government employee",
            "Self-employed",
            "Other"
        ]
    )

    tax_regime = st.radio(
        "4. Which income tax regime do you follow?",
        [
            "New tax regime",
            "Old tax regime",
            "Not sure"
        ]
    )

    employer_nps = st.radio(
        "5. Does your employer contribute to NPS?",
        [
            "Yes",
            "No",
            "I don't know"
        ]
    )

    money_need = st.selectbox(
        "6. When might you need this money?",
        [
            "Mainly after retirement",
            "Within 5 years",
            "Within 5–10 years",
            "Not sure"
        ]
    )
       job_change = st.radio(
        "7. Are you planning to leave or change your job soon?",
        [
            "No",
            "Yes",
            "Not sure"
        ]
    )
    if st.button("Show My Guidance", use_container_width=True):

        st.subheader("5. Understand early withdrawals")

        st.write(
            "**EPF:** Eligible members may make partial withdrawals "
            "for specified needs such as illness, education, marriage "
            "and housing. Full settlement has separate conditions."
        )

        st.write(
            "**NPS:** Tier I is a retirement-focused account. "
            "Partial withdrawals and early exit are allowed only "
            "under specified conditions. Early exit may require "
            "a large part of the balance to be used for an annuity."
        )

        st.warning(
            "If you may need this money soon, do not assume you can "
            "withdraw all of it whenever you want. Check the latest "
            "rules before contributing or withdrawing."
        )

        st.caption(
            "Rules differ by scheme, employment category and "
            "membership. Check the official sources below."
        )

        st.markdown(
            "[EPFO withdrawal information](https://www.epfindia.gov.in/) "
            "| [PFRDA NPS exit rules](https://www.pfrda.org.in/en/exit-nps)"
        )
   
        st.subheader("6. What happens if you change your job?")

        if job_change == "Yes":
            st.write(
                "When you join another eligible employer, you can "
                "usually transfer your existing EPF balance to your "
                "new employer's EPF account using your UAN. "
                "Avoid withdrawing your savings without first "
                "understanding the tax and withdrawal consequences."
            )
        elif job_change == "No":
            st.write(
                "Continue checking your EPF passbook and keep your "
                "UAN details updated. Your EPF savings can continue "
                "supporting your retirement planning."
            )
        else:
            st.write(
                "If you change jobs in the future, remember that "
                "transferring your EPF balance is generally an option. "
                "Check the current EPFO rules before withdrawing."
            )

        st.divider()
        st.header("Your retirement planning guide")

        st.write(f"**Your age:** {age}")
        st.write(f"**Monthly Basic Salary + DA:** ₹{salary:,.0f}")
        st.write(f"**Employment:** {employment}")
        
        st.subheader("Your estimated monthly EPF contribution")

        employee_epf = salary * 0.12
        employer_contribution = salary * 0.12

        st.write(
            f"**Your contribution (12%):** ₹{employee_epf:,.0f}"
        )

        st.write(
            f"**Illustrative employer contribution (12%):** "
            f"₹{employer_contribution:,.0f}"
        )

        st.info(
            "Example only: This assumes the full Basic Salary + DA "
            "is used as the PF contribution wage. Actual contributions "
            "may differ due to applicable wage limits, membership "
            "rules and employer policies. The employer contribution "
            "may also include an EPS pension portion."
        )


        st.subheader("1. Understanding EPF")

        if employment == "Private sector employee":
            st.write(
                "If you are an eligible private-sector employee, "
                "EPF may be part of your employment benefits. "
                "Check your appointment letter and payslip to understand "
                "your membership and contributions."
            )
        elif employment in [
            "Central government employee",
            "State government employee"
        ]:
            st.write(
                "Government employees may be covered by different "
                "retirement schemes depending on their service and "
                "appointment conditions. Check your service rules."
            )
        else:
            st.write(
                "Your EPF eligibility depends on your employment "
                "arrangement and applicable membership rules."
            )

        st.subheader("2. Understanding NPS")

        st.write(
            "NPS can be an additional retirement savings option "
            "where you are eligible. It is different from EPF and "
            "has market-linked returns, which are not guaranteed."
        )
            st.info(
            "Can you have both EPF and NPS? Yes. Eligible employees "
            "can have EPF through their employment and also contribute "
            "to NPS. They are separate retirement savings schemes. "
            "Check the applicable tax and withdrawal rules before "
            "making additional contributions."
        )
        if employer_nps == "Yes":
            st.write(
                "Ask your HR department for the employer's NPS "
                "contribution percentage and the applicable tax treatment."
            )
        elif employer_nps == "No":
            st.write(
                "You can learn about individual NPS contributions "
                "and their withdrawal conditions before considering "
                "whether they suit your needs."
            )
        else:
            st.write(
                "Ask HR whether your organisation offers employer "
                "NPS contributions."
            )

                        st.subheader("3. Tax regime considerations")

        if tax_regime == "Old tax regime":
            st.write(
                "Some eligible retirement contributions may qualify "
                "for deductions under the old tax regime. Check the "
                "specific conditions and limits."
            )
        elif tax_regime == "New tax regime":
            st.write(
                "The new tax regime has different deduction rules. "
                "Employer NPS contributions may receive tax treatment "
                "subject to applicable conditions and limits."
            )
        else:
            st.write(
                "Compare both tax regimes using your complete income "
                "and eligible deductions before deciding."
            )

        st.subheader("3. Tax regime considerations")

        if tax_regime == "Old tax regime":
            st.write(
                "Under the old tax regime, eligible employee EPF "
                "contributions can qualify under Section 80C, "
                "within the combined deduction limit of ₹1.5 lakh."
            )
            st.write(
                "Eligible personal NPS contributions may also qualify "
                "under Sections 80CCD(1) and 80CCD(1B), subject to "
                "their limits and conditions. The additional "
                "80CCD(1B) limit is up to ₹50,000."
            )

        elif tax_regime == "New tax regime":
            st.write(
                "Under the new tax regime, personal EPF and NPS "
                "contributions generally do not qualify for the "
                "usual Section 80C and personal NPS deductions."
            )
            st.write(
                "However, eligible employer contributions to NPS "
                "may qualify for a tax deduction under Section "
                "80CCD(2), subject to applicable limits."
            )

        else:
            st.write(
                "Compare both tax regimes using your annual salary, "
                "eligible deductions and employer NPS contribution. "
                "The better option depends on your complete tax situation."
            )

        st.info(
            "Important: A tax deduction does not automatically mean "
            "you should invest. Compare your total tax and retirement "
            "needs before deciding. Tax rules and limits can change."
        )

        st.subheader("4. When will you need the money?")

        if money_need == "Mainly after retirement":
            st.write(
                "You can explore long-term retirement options, "
                "but understand the withdrawal and exit rules first."
            )
        elif money_need == "Within 5 years":
            st.warning(
                "Be careful with money that you may need soon. "
                "EPF and NPS have withdrawal conditions and may not "
                "be suitable for every short-term financial need."
            )
        elif money_need == "Within 5–10 years":
            st.write(
                "Consider your expected financial needs and the "
                "withdrawal restrictions of each retirement scheme."
            )
        else:
            st.write(
                "First identify your emergency savings and future "
                "financial needs before evaluating long-term options."
            )

        st.divider()

        st.success(
            "Remember: For many eligible private-sector employees, "
            "EPF is linked to their employment, while NPS may be "
            "an additional option. They are not necessarily "
            "either-or choices."
        )

        st.caption(
            "Verify current rules with EPFO, PFRDA and the Income Tax "
            "Department. Your employer's HR/payroll team can clarify "
            "your specific employment benefits."
        )

        st.markdown(
            "[Official EPFO website](https://www.epfindia.gov.in/) "
            "| [Official PFRDA website](https://www.pfrda.org.in/)"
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
    st.subheader("Plan and understand your future retirement savings")

    st.write(
        "Estimate how your EPF contributions and existing savings "
        "may grow until retirement."
    )

    st.info(
        "Enter your monthly employer EPF share from your payslip. "
        "Do not enter the employer's EPS pension share here."
    )

    st.divider()

    st.header("1. Your Details")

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

    monthly_salary = st.number_input(
        "Monthly Basic Salary + DA (₹)",
        min_value=0,
        value=25000,
        step=1000
    )

    existing_balance = st.number_input(
        "Your current EPF balance (₹)",
        min_value=0,
        value=0,
        step=5000
    )

    employer_contribution = st.number_input(
        "Monthly employer EPF contribution (₹)",
        min_value=0,
        value=917,
        step=100
    )

    salary_increment = st.number_input(
        "Expected yearly salary increment (%)",
        min_value=0.0,
        max_value=30.0,
        value=5.0,
        step=0.5
    )

    st.divider()

    st.header("2. Growth Assumptions")

    annual_return = st.number_input(
        "Assumed annual EPF interest rate (%)",
        min_value=0.0,
        max_value=15.0,
        value=8.25,
        step=0.25
    )

    inflation = st.number_input(
        "Assumed yearly inflation (%)",
        min_value=0.0,
        max_value=15.0,
        value=6.0,
        step=0.5
    )

    if retirement_age <= current_age:

        st.error("Retirement age must be greater than your current age.")

    elif monthly_salary <= 0:

        st.error("Please enter a monthly salary greater than zero.")

    else:

        years = retirement_age - current_age
        monthly_rate = (annual_return / 100) / 12

        employee_contribution = monthly_salary * 0.12

        st.write("### Estimated monthly contributions")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Your estimated EPF contribution",
                f"₹{employee_contribution:,.0f}"
            )

        with col2:
            st.metric(
                "Employer EPF contribution",
                f"₹{employer_contribution:,.0f}"
            )

        st.caption(
            "Employee contribution is estimated at 12% of the salary "
            "entered. Actual contributions depend on EPFO rules and "
            "your payroll arrangement."
        )

        # Calculate balance month by month

        balance = float(existing_balance)
        current_salary = float(monthly_salary)
        current_employer = float(employer_contribution)

        yearly_data = []

        yearly_data.append({
            "Year": 0,
            "Estimated Balance": balance
        })

        for year in range(1, years + 1):

            if year > 1:
                current_salary *= (1 + salary_increment / 100)
                current_employer *= (1 + salary_increment / 100)

            monthly_employee = current_salary * 0.12
            monthly_total = monthly_employee + current_employer

            for month in range(12):

                balance = balance * (1 + monthly_rate) + monthly_total

            yearly_data.append({
                "Year": year,
                "Estimated Balance": balance
            })

        total_contributions = (
            sum(
                (monthly_salary * 0.12 * (1 + salary_increment / 100) ** y)
                * 12
                for y in range(years)
            )
            + sum(
                (employer_contribution * (1 + salary_increment / 100) ** y)
                * 12
                for y in range(years)
            )
        )

        total_invested = existing_balance + total_contributions
        estimated_growth = balance - total_invested

        inflation_adjusted = balance / (
            (1 + inflation / 100) ** years
        )

        def indian_format(number):

            number = str(round(number))
            if len(number) <= 3:
                return number

            last_three = number[-3:]
            remaining = number[:-3]

            parts = []

            while len(remaining) > 2:
                parts.insert(0, remaining[-2:])
                remaining = remaining[:-2]

            if remaining:
                parts.insert(0, remaining)

            return ",".join(parts + [last_three])

        st.divider()

        st.header("3. Your Retirement Estimate")

        st.metric(
            "Estimated Retirement Amount",
            f"₹{indian_format(balance)}"
        )

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Total Contributions + Existing Balance",
                f"₹{indian_format(total_invested)}"
            )

        with col2:
            st.metric(
                "Estimated Growth",
                f"₹{indian_format(estimated_growth)}"
            )

        st.subheader("What could this amount be worth today?")

        st.metric(
            "Inflation-adjusted value",
            f"₹{indian_format(inflation_adjusted)}"
        )

        st.write(
            f"Your savings are projected over {years} years, "
            "using the assumptions you entered."
        )

        st.divider()

        st.subheader("4. Your Savings Growth Chart")

        chart_data = pd.DataFrame(yearly_data)

        st.line_chart(
            chart_data,
            x="Year",
            y="Estimated Balance"
        )

    st.warning(
        "This is an educational projection, not a guaranteed EPF "
        "balance. Interest rates, salary, contributions and rules "
        "may change. Inflation-adjusted value is an estimate."
    )

    st.caption(
        "Actual EPF interest is declared by the government. "
        "This calculator does not include taxes or EPS pension benefits."
    )


# ---------------- AI ASSISTANT PAGE ----------------

elif page == "Ask Work2Wealth":

    st.title("🤖 Ask Work2Wealth")

    st.write(
        "Your friendly AI assistant for EPF, NPS and retirement planning."
    )

    st.info(
        "Ask questions in simple English or Telugu. "
        "Work2Wealth helps you understand financial concepts."
    )

    api_key = st.secrets.get("GEMINI_API_KEY", "")

    if not api_key:

        st.warning(
            "AI assistance is temporarily unavailable. "
            "Please check the Gemini API configuration."
        )

    else:

        import requests

        if "ww_chat_history" not in st.session_state:
            st.session_state.ww_chat_history = []

        if "ww_question_count" not in st.session_state:
            st.session_state.ww_question_count = 0

        MAX_QUESTIONS = 20

        col1, col2 = st.columns(2)

        with col1:
            language = st.selectbox(
                "Choose response language",
                ["English", "Telugu"]
            )

        with col2:
            if st.button("🗑️ Clear Chat", use_container_width=True):
                st.session_state.ww_chat_history = []
                st.rerun()

        st.caption(
            f"Questions used: {st.session_state.ww_question_count}"
            f" / {MAX_QUESTIONS} per browser session"
        )

        st.divider()

        st.subheader("Try asking Work2Wealth")

        sample_questions = [
            "Is EPF compulsory for private employees?",
            "What is the difference between EPF and NPS?",
            "How much does my employer contribute to EPF?"
        ]

        sample_cols = st.columns(3)

        selected_question = None

        for i, question in enumerate(sample_questions):
            with sample_cols[i]:
                if st.button(
                    question,
                    key=f"ww_sample_{i}",
                    use_container_width=True
                ):
                    selected_question = question

        # Display previous conversation

        for message in st.session_state.ww_chat_history:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        user_question = st.chat_input(
            "Ask your EPF or NPS question..."
        )

        if selected_question:
            user_question = selected_question

        if user_question:

            if st.session_state.ww_question_count >= MAX_QUESTIONS:

                st.warning(
                    "You have reached the 20-question session limit. "
                    "You can continue in a new browser session."
                )

            else:

                st.session_state.ww_question_count += 1

                st.session_state.ww_chat_history.append({
                    "role": "user",
                    "content": user_question
                })

                with st.chat_message("user"):
                    st.markdown(user_question)

                conversation = "\n".join(
                    f"{'User' if m['role'] == 'user' else 'Assistant'}: "
                    f"{m['content']}"
                    for m in st.session_state.ww_chat_history
                )

                if language == "Telugu":
                    language_instruction = (
                        "Respond in simple, natural Telugu. "
                        "Keep important financial terms in English "
                        "where useful."
                    )
                else:
                    language_instruction = (
                        "Respond in simple, beginner-friendly English."
                    )

                instructions = f"""
                You are Work2Wealth, a friendly financial education
                assistant for people in India.

                {language_instruction}

                Explain EPF, NPS, retirement planning, salary deductions,
                savings, budgeting, compound interest and inflation.

                Use practical Indian examples and rupees.

                Explain whether EPF is generally linked to eligible
                private-sector employment and whether NPS may be an
                additional option.

                Never invent financial figures or guarantee returns.
                Do not provide personalised investment, tax or legal advice.
                Explain important withdrawal restrictions clearly.
                Recommend official EPFO, PFRDA or Income Tax sources
                when current rules need verification.

                If a question is unrelated to finance, politely explain
                that you specialise in financial education.

                Be accurate, friendly and respectful.
                """

                with st.chat_message("assistant"):

                    with st.spinner("Work2Wealth AI is thinking..."):

                        try:

                            api_url = (
                                "https://generativelanguage.googleapis.com/"
                                "v1beta/models/gemini-3.8-flash:generateContent"
                            )

                            payload = {
                                "contents": [
                                    {
                                        "parts": [
                                            {
                                                "text": (
                                                    instructions
                                                    + "\n\n"
                                                    + conversation
                                                )
                                            }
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
                                timeout=60
                            )

                            if api_response.status_code != 200:

                                answer = (
                                    "Sorry, Work2Wealth AI is temporarily "
                                    "unavailable. Please try again later."
                                )

                            else:

                                data = api_response.json()

                                answer = (
                                    data["candidates"][0]
                                    ["content"]["parts"][0]["text"]
                                )

                            st.markdown(answer)

                            st.session_state.ww_chat_history.append({
                                "role": "assistant",
                                "content": answer
                            })

                        except requests.exceptions.Timeout:

                            st.warning(
                                "The response is taking too long. "
                                "Please try again."
                            )

                        except requests.exceptions.RequestException:

                            st.warning(
                                "Unable to connect to Work2Wealth AI. "
                                "Please check your internet connection."
                            )

                        except (KeyError, IndexError, TypeError, ValueError):

                            st.warning(
                                "We couldn't process that response. "
                                "Please try asking again."
                            )

                        except Exception:

                            st.warning(
                                "Something went wrong. "
                                "Please try again later."
                            )


# ---------------- FOOTER ----------------

# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "© 2026 Work2Wealth | Financial Education for Everyone"
)

st.caption(
    "Educational information only. This platform does not provide "
    "personalised financial, investment or tax advice."
)

