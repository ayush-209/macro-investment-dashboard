import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(layout="wide")

# ---------------- LOAD DATA ----------------
df = pd.read_csv("data.csv")

st.title("Macroeconomic Indicators & Investment Behaviour (India)")
st.markdown("Interactive dashboard analysing macro trends, investor participation, and market signals (2010–2024)")

# ---------------- KPI SECTION ----------------
st.subheader("Key Metrics")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Avg GDP Growth", f"{df['GDP'].mean():.2f}%")
c2.metric("Avg Inflation", f"{df['Inflation'].mean():.2f}%")
c3.metric("Avg NIFTY Return", f"{df['NiftyReturn'].mean():.2f}%")
c4.metric("Demat Growth", f"{df['DematAccounts'].iloc[-1] / df['DematAccounts'].iloc[0]:.1f}x")

# ---------------- FILTERS ----------------
st.sidebar.header("Filters")

years = st.sidebar.slider("Select Year Range", int(df.Year.min()), int(df.Year.max()), (2010, 2024))

df = df[(df["Year"] >= years[0]) & (df["Year"] <= years[1])]

# ---------------- REGIME CLASSIFICATION ----------------
def classify_regime(row):
    if row["Inflation"] > 6:
        return "High Inflation"
    elif row["GDP"] < 0:
        return "Recession"
    elif row["RepoRate"] < 5:
        return "Easy Money"
    else:
        return "Stable Growth"

df["Regime"] = df.apply(classify_regime, axis=1)

# ---------------- INVESTMENT SIGNAL ----------------
def investment_signal(row):
    if row["RepoRate"] < 5 and row["GDP"] > 6:
        return "Strong Buy"
    elif row["Inflation"] > 6:
        return "Caution"
    else:
        return "Neutral"

df["Signal"] = df.apply(investment_signal, axis=1)

# ---------------- MACRO CHARTS ----------------
st.subheader("Macroeconomic Indicators")

col1, col2 = st.columns(2)

col1.plotly_chart(
    px.line(df, x="Year", y="GDP", markers=True, title="GDP Growth"),
    use_container_width=True
)

col2.plotly_chart(
    px.line(df, x="Year", y="Inflation", markers=True, title="Inflation"),
    use_container_width=True
)

col3, col4 = st.columns(2)

col3.plotly_chart(
    px.line(df, x="Year", y="RepoRate", markers=True, title="Repo Rate"),
    use_container_width=True
)

col4.plotly_chart(
    px.line(df, x="Year", y="Unemployment", markers=True, title="Unemployment"),
    use_container_width=True
)

# ---------------- MARKET BEHAVIOUR ----------------
st.subheader("Market Behaviour")

col5, col6 = st.columns(2)

col5.plotly_chart(
    px.bar(df, x="Year", y="NiftyReturn", color="Signal", title="NIFTY Returns with Investment Signals"),
    use_container_width=True
)

col6.plotly_chart(
    px.line(df, x="Year", y="DematAccounts", markers=True, title="Demat Accounts Growth"),
    use_container_width=True
)

# ---------------- REGIME SCATTER ----------------
st.subheader("Economic Regime Mapping")

fig = px.scatter(
    df,
    x="Inflation",
    y="GDP",
    color="Regime",
    size="DematAccounts",
    hover_data=["Year"],
    title="Macro Regime Classification"
)

st.plotly_chart(fig, use_container_width=True)

# ---------------- CORRELATION ----------------
st.subheader("Correlation Matrix")

corr = df.select_dtypes(include='number').corr()

st.plotly_chart(
    px.imshow(corr, text_auto=True, title="Correlation Analysis"),
    use_container_width=True
)

# ---------------- SCORECARD ----------------
st.subheader("Macroeconomic Scorecard")

latest = df.iloc[-1]

score = 0

if latest["GDP"] > 6:
    score += 1
if latest["Inflation"] < 6:
    score += 1
if latest["RepoRate"] < 6:
    score += 1

if score == 3:
    outlook = "Favourable"
elif score == 2:
    outlook = "Moderate"
else:
    outlook = "Risky"

st.metric("Current Market Outlook", outlook)

# ---------------- INSIGHTS ----------------
st.subheader("Business Insights")

st.markdown("""
- Low interest rate environments (<5%) align with higher market participation and investor inflows  
- Inflation above 6% is associated with weaker or volatile equity returns  
- Post-crisis recovery phases (2021–2023) show strong momentum-driven gains  
- Demat accounts have grown ~10x, indicating a structural shift toward retail investing  
- Combined macro stability (growth + controlled inflation + moderate rates) drives stronger investment behaviour than individual indicators  
""")