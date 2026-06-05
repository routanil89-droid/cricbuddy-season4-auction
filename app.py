import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="CricBuddy Season 4 Auction",
    page_icon="🏏",
    layout="wide"
)

# -----------------------------
# CONFIG
# -----------------------------
TOTAL_PURSE = 220

st.title("🏏 CricBuddy Season 4 - Live Auction Dashboard")
st.markdown("### Battle of the Champions")

# -----------------------------
# LOAD DATA
# -----------------------------
try:
    auction_df = pd.read_csv("auction_data.csv")
except:
    st.warning("auction_data.csv not found")
    st.stop()

# Expected Columns:
# Player, Team, Price, Role

sold_df = auction_df[auction_df["Team"].notna()]

# -----------------------------
# SUMMARY
# -----------------------------
st.subheader("Auction Summary")

total_players_sold = len(sold_df)
total_spend = sold_df["Price"].sum()

col1, col2 = st.columns(2)

with col1:
    st.metric("Players Sold", total_players_sold)

with col2:
    st.metric("Total Spend", f"₹{int(total_spend)}")

# -----------------------------
# TEAM SUMMARY
# -----------------------------
st.subheader("Team Purse")

team_summary = (
    sold_df.groupby("Team")
    .agg(
        Spend=("Price", "sum"),
        Players=("Player", "count")
    )
    .reset_index()
)

team_summary["Purse Left"] = TOTAL_PURSE - team_summary["Spend"]

st.dataframe(team_summary, use_container_width=True)

# -----------------------------
# CHART
# -----------------------------
st.subheader("Remaining Purse")

chart_df = team_summary.set_index("Team")

st.bar_chart(chart_df["Purse Left"])

# -----------------------------
# RECENT PURCHASES
# -----------------------------
st.subheader("Recent Purchases")

st.dataframe(
    sold_df.sort_values(
        by="Price",
        ascending=False
    ),
    use_container_width=True
)

# -----------------------------
# ROLE ANALYSIS
# -----------------------------
st.subheader("Role Distribution")

role_summary = (
    sold_df.groupby(["Team", "Role"])
    .size()
    .unstack(fill_value=0)
)

st.dataframe(role_summary)

# -----------------------------
# MOST EXPENSIVE PLAYER
# -----------------------------
if len(sold_df) > 0:
    expensive = sold_df.loc[sold_df["Price"].idxmax()]

    st.subheader("Most Expensive Buy")

    st.success(
        f"{expensive['Player']} "
        f"→ {expensive['Team']} "
        f"(₹{expensive['Price']})"
    )

# -----------------------------
# AUTO REFRESH
# -----------------------------
st.caption("Refresh browser to get latest auction updates")
