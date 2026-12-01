import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns 
import os
import warnings 
warnings.filterwarnings('ignore')

st.set_page_config(page_title="Black Friday Sales Analysis Dashboard", page_icon=":bar_chart", layout="wide")

st.title(" :bar_chart: Black Friday Sales EDA")

df = pd.read_csv("clean_data.csv")

# Collapsible section jahan user poora CSV dekh aur download kar sake
with st.expander("View / Download Dataset (5,891 rows)"):
    st.dataframe(df.head(100))  # Top 100 rows
    
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="Download Clean CSV",
        data=csv,
        file_name="clean_black_friday_data.csv",
        mime="text/csv"
    )

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Gender And Age Distribution", 
    "City Distribution", 
    "Occupation", 
    "Residence Stability", 
    "Product Analysis"
])

with tab1:
    col1, col2  = st.columns(2)

    with col1:
        st.subheader("Gender Distribution")
        fig1, ax1 = plt.subplots(figsize=(12, 8))
        df["Gender"].value_counts().plot.pie(
            title="Gender",
            explode=(0.1, 0),
            labels=["Male", "Female"],
            autopct="%1.1f%%",
            shadow=True,
            ax=ax1
        )
        ax1.set_ylabel("")  
        st.pyplot(fig1)

    with col2:
        st.subheader("Age & Purchase")
        fig2, ax2 = plt.subplots(figsize=(6, 4))
        df.groupby("Age")["Purchase"].sum().plot.bar(title="Age & Purchase", ax=ax2)
        ax2.tick_params(axis="x", rotation=45)
        sns.despine(ax=ax2)
        st.pyplot(fig2)

    col3, col4 = st.columns(2)

    with col3:
        st.subheader("Age&Gender Distribution")
        fig3, ax3 = plt.subplots(figsize=(6, 4))
        sns.countplot(data=df, x="Age", hue="Gender", ax=ax3)
        ax3.set_title("Age & Gender")
        sns.despine(ax=ax3)
        st.pyplot(fig3)

    with col4:
        st.subheader("Mean Purchase by Gender")
        fig4, ax4 = plt.subplots(figsize=(6, 4))
        mean_gender = df.groupby("Gender")["Purchase"].mean()
        ax4.plot(mean_gender.index, mean_gender.values, "ro", markersize=10)
        ax4.set_title("Mean Purchase of Different Gender")
        ax4.set_ylabel("Mean Purchase")
        sns.despine(ax=ax4)
        st.pyplot(fig4)

    st.markdown("---")
    st.info("""
    **Key Takeaways — Age&Gender:**
    * **Male customers dominate volume** (~72% of total customers), driving the bulk of overall revenue.
    * **26–35 age group** has the highest count as well as they are the highest-spending segment across both genders.
    * **Average spend per transaction is fairly close between both genders, though female shoppers spend slightly more on average despite making up a smaller share of total customers.**
    """)

with tab2:
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("City-wise Customer Share")
        fig5, ax1 = plt.subplots(figsize=(12, 8))
        df.groupby("City_Category")["User_ID"].count().plot.pie(
            title="City Category", 
            startangle=90,
            explode=(0.1, 0, 0),
            autopct="%1.1f%%",
            shadow=True,
            ax=ax1
        )
        ax1.set_ylabel("")
        st.pyplot(fig5)
    with col2:
        st.subheader("City-wise Total Spend")
        fig6, ax2 = plt.subplots(figsize=(12, 8))
        df.groupby("City_Category")["Purchase"].sum().plot.pie(
            title=("City Wise Total Spend"),
            startangle=90,
            explode=(0.1, 0, 0),
            autopct="%1.1f%%",
            shadow=True,
            ax=ax2
        )
        ax2.set_ylabel("")
        st.pyplot(fig6)

    _, col_mid, _ = st.columns([1, 2, 1])
    with col_mid:
        st.subheader("Mean Spend by City")
        fig7, ax3 = plt.subplots(figsize=(6, 4))
        mean_city = df.groupby("City_Category")["Purchase"].mean()
        ax3.plot(mean_city.index, mean_city.values, "ro", markersize=10)
        ax3.set_title("Mean Purchase of Different Cities")
        ax3.set_ylabel("Mean Purchase")
        sns.despine(ax=ax3)
        st.pyplot(fig7)

    st.markdown("---")
    st.info("""
**Key Takeaways — City-wise Analysis:**
* **City C** drives more than half of our total Black Friday customer base and sales volume.
* **City B** has fewer customers, yet they are our highest-value shoppers—spending roughly **$32.5k more than City C** and **$65.6k more than City A** per customer on average.
* **City A** records both the lowest customer count and the lowest average spend, highlighting a key gap for future marketing campaigns.
""")

with tab3:
    st.subheader("Customer Count by Occupation")
    fig8, ax1 = plt.subplots(figsize=(8, 3.5))
    df["Occupation"].value_counts().sort_values().plot(kind="bar", color="coral", ax=ax1)
    ax1.set_title("Customer Count by Occupation")
    ax1.set_xlabel("Occupation")
    ax1.set_ylabel("Customer Count")
    st.pyplot(fig8)

    st.subheader("Mean Purchase by Occupation")
    fig9, ax2 = plt.subplots(figsize=(8, 3.5))
    df.groupby("Occupation")["Purchase"].mean().sort_values().plot.bar(
        title="Mean Purchase of Different Occupations",
        color="violet",
        ax=ax2
    )
    ax2.set_xlabel("Occupation")
    ax2.set_ylabel("Mean Purchase")
    sns.despine(ax=ax2)
    st.pyplot(fig9)

    st.markdown("---")
    st.info("""
**Key Takeaways — Occupation Analysis:**
* **High-Volume Segments:** Customer distribution shows a steep drop-off, with **Occupations 4, 0, 7, 1, and 17** making up the vast majority of our shopper base.
* **High-Value Niche:** While most occupations cluster around **$800k–$1M** in average spend, **Occupations 18 and 19** are our highest spenders—despite being among the least common customer groups.
* **Strategic Split:** Volume-driven campaigns should target the top 5 occupations, while premium/high-ticket offers should be tailored specifically for Occupations 18 and 19.
""")

with tab4:

  col1, col2 = st.columns(2)

  with col1:
    st.subheader("Customer Share by Years in City")
    fig10, ax1 = plt.subplots(figsize=(6, 4))
    df["Stay_In_Current_City_Years"].value_counts().plot.pie(
        title="Years in City",
        startangle=90,
        explode=(0.1, 0, 0, 0, 0),
        autopct="%1.1f%%",
        shadow=True,
        ax=ax1
    )
    st.pyplot(fig10)

  with col2:
    st.subheader("Mean Purchase by Years in City")
    fig11, ax2 = plt.subplots(figsize=(6, 4))
    mean_stay = df.groupby("Stay_In_Current_City_Years")["Purchase"].mean()
    mean_stay.plot.bar(
        title="Mean Purchase by Years in City",
        color="cyan",
        ax=ax2
    )
    sns.despine(ax=ax2)
    st.pyplot(fig11)

    st.markdown("---")
    st.info("""
**Key Takeaways — Residence Stability:**
* **Strong Newcomer Appeal:** Residents who have lived in the city for **1 year or less** make up roughly half of our Black Friday customer base.
* **Higher Long-Term Value:** Customers with longer city tenure spend slightly more on average than newcomers.
* **Retention Opportunity:** Understanding what keeps long-term residents loyal can help convert our large newcomer base into repeat, high-value customers over time.
""")

with tab5:
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Total Products Sold by Category")
        fig12, ax1 = plt.subplots(figsize=(6, 4))
        df[["Product_Category_1", "Product_Category_2", "Product_Category_3"]].sum().plot.bar(
            title="Products Sold",
            color="gold",
            ax=ax1
        )
        ax1.tick_params(axis="x", rotation=0)
        sns.despine(ax=ax1)
        st.pyplot(fig12)

    with col2:
        st.subheader("Mean Product Categories by City")
        fig13, ax2 = plt.subplots(figsize=(6, 4))
        df.groupby("City_Category")[["Product_Category_1", "Product_Category_2", "Product_Category_3"]].mean().plot.bar(
            title="Mean Product Category by City",
            ax=ax2
        )
        ax2.tick_params(axis="x", rotation=0)
        sns.despine(ax=ax2)
        ax2.legend(loc="upper center", bbox_to_anchor=(0.5, -0.15), ncol=3, frameon=False)
        fig13.tight_layout()
        st.pyplot(fig13)

    _, col_mid, _ = st.columns([1, 3, 1])
    with col_mid:
        st.subheader("Mean Product Categories by Occupation")
        fig14, ax3 = plt.subplots(figsize=(8, 3.5))
        df.groupby("Occupation")[["Product_Category_1", "Product_Category_2", "Product_Category_3"]].mean().plot.line(
            title="Product Category Trends Across Occupations",
            ax=ax3
        )
        ax3.set_xlabel("Occupation")
        ax3.set_ylabel("Mean Value")
        sns.despine(ax=ax3)
        ax3.legend(loc="upper center", bbox_to_anchor=(0.5, -0.22), ncol=3, frameon=False)
        fig14.tight_layout()
        st.pyplot(fig14)

        st.markdown("---")
        st.info("""
**Key Takeaways — Product Analysis:**
* **Universal Top Performer:** **Product Category 2** consistently leads across all three views, making it our most popular category overall.
* **Cross-Segment Appeal:** Category 2's dominance holds true regardless of **city tier** or **customer occupation**, showing broad market demand.
* **Inventory Priority:** Prioritizing stock levels, promotions, and cross-selling bundles around Category 2 will have the widest revenue impact.
""")
        