# Black Friday Sales Analysis Dashboard

An interactive Streamlit dashboard analyzing customer purchasing behavior across **5,891 unique shoppers** from the Black Friday retail dataset. Built to uncover actionable insights across demographics, city tiers, residence stability, occupations, and product categories.

**Live Dashboard:** https://black-friday-sales-dashboard-nrk6y9twaagmnstq6c6omd.streamlit.app/

---

## Dashboard Structure
The app is organized into 5 interactive tabs:
1. **Age&Gender:** Gender and age-group distribution alongside average spend comparisons.
2. **City Analysis:** Customer volume, total sales share, and average spend across City Tiers A, B, and C.
3. **Residence Stability:** Purchasing trends based on how long customers have lived in their current city.
4. **Occupation Analysis:** Customer volume vs. average spend across 21 occupation segments.
5. **Product Categories:** Demand distribution across Product Categories 1, 2, and 3 by city and occupation.

---

## Key Business Insights
* **Age&Gender:** Male shoppers drive the majority of sales volume, though female shoppers spend slightly more per customer on average. The **26–35 age group** is the top-spending segment.
* **City Tiers:** **City C** accounts for over half of total customer volume, while **City B** customers are the highest spenders—averaging **~$32.5k more than City C** and **~$65.6k more than City A** per customer.
* **Residence Stability:** Newcomers (1 year or less in the city) make up roughly half of the customer base, while long-term residents spend slightly more on average—highlighting a strong retention opportunity.
* **Occupations:** Customer volume is concentrated but in a few occupations (4, 0, 7, 1, 17) the count is high, whereas **Occupations 18 and 19** record the highest average spend despite being niche segments.
* **Products:** **Product Category 2** is consistently the most popular category across all cities and occupation groups.

---

## Tech Stack
* **Language:** Python
* **Data Processing:** Pandas
* **Visualization:** Matplotlib, Seaborn
* **Web App:** Streamlit

---
<img width="1821" height="818" alt="Screenshot_20261204142155" src="https://github.com/user-attachments/assets/f346f318-0f49-443f-97e5-f94524a5cb3e" />

--------------------------------------------------------------------------------------------------------------------------------------------------------

<img width="1765" height="799" alt="Screenshot_20261204142320" src="https://github.com/user-attachments/assets/ac2a8635-0537-477d-8dee-e41145ff05c3" />

-------------------------------------------------------------------------------------------------------------------------------------------------------

<img width="1196" height="846" alt="Screenshot_20261204142349" src="https://github.com/user-attachments/assets/ec1482bb-dd65-49a7-8eb7-1e975fa93ec0" />



## Run Locally

```bash
git clone [https://github.com/anshumankunwar/black-friday-sales-dashboard.git](https://github.com/anshumankunwar/black-friday-sales-dashboard.git)
cd black-friday-sales-dashboard
pip install -r requirements.txt
streamlit run dashboard.py
