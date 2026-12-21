<div align="center">

# 🍽️ Zomato Restaurant Data — Exploratory Data Analysis

**Which restaurants win customers, which ones get rated well, and does going online help?**
Ten business questions, answered with Python.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-data%20analysis-150458?logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-charts-11557C)
![Seaborn](https://img.shields.io/badge/Seaborn-visuals-4C72B0)
![Jupyter](https://img.shields.io/badge/Jupyter-notebook-F37626?logo=jupyter&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-green)

</div>

<p align="center">
  <img src="images/q1_votes_by_type.png" width="46%" alt="Votes by restaurant type">
  <img src="images/q9_rating_by_online_order.png" width="38%" alt="Ratings by online ordering">
</p>

---

## 👋 Hi, I'm Abhinav

I'm a Biotechnology Engineering student at UIET, Panjab University, and I'm teaching myself data analytics, with an eye on becoming a data analyst. I also run **[Classmate AI](https://classmateai.in)**, an AI-powered Maths and Science tutoring platform for Class 8 to 10 students.

This project is my first full pass at the analyst workflow on a real dataset: **clean the data, ask sharp questions, and let the numbers talk.** Food is a good subject for that, because everyone has an opinion about restaurants and the data sometimes disagrees with them.

---

## 🎯 What this project is about

A Zomato dataset of **148 restaurants** lists each restaurant's type, rating, votes, approximate cost for two, and whether it offers online ordering or table booking. I used it to answer ten questions a restaurant owner or a food-delivery business might ask.

## ✨ Key findings

| # | Finding | Number |
|---|---------|--------|
| 1 | **Dining dominates** the sample | 110 of 148 restaurants (74.3%) and 52.0% of all votes |
| 2 | …but Dining is **rated lowest** and is the **cheapest** | Average rating 3.57 vs 3.91 for "Other"; average cost for two about 357 vs about 671 for Buffet |
| 3 | **Online ordering goes with better ratings** | Median rating 3.9 with online ordering vs 3.4 without |
| 4 | **Table booking is rare** | Only 8 restaurants (5.4%) offer it |
| 5 | **Popularity is concentrated** | The top 2 restaurants hold 23.7% of all votes; the median restaurant has just 43.5 |
| 6 | **Ratings and votes move together, but only moderately** | Pearson r = 0.49, Spearman ρ = 0.65 |

---

## 🔍 The ten questions

### 1. How many votes did each restaurant type receive?
Dining got 20,363 votes, more than the other three types combined.

<img src="images/q1_votes_by_type.png" width="560" alt="Votes by type">

### 2. How many restaurants offer table booking?
Only 8 of 148. It's a rare feature in this sample.

<img src="images/q2_table_booking.png" width="560" alt="Table booking">

### 3. Which five restaurants have the most votes?
Empire Restaurant (4,884) and Meghana Foods (4,401) are far ahead. Note that **Onesta appears twice** with identical votes because it is listed under both *Cafes* and *Other*, so the top five contains only four distinct restaurants.

<img src="images/q3_top5_votes.png" width="620" alt="Top 5 restaurants">

### 4. Is there a relationship between rating and votes?
Yes, but a loose one. The biggest vote counts sit at ratings of 4.1 or higher, yet 20 of the 59 restaurants rated 3.8 to 4.2 have under 100 votes. **A good rating alone doesn't bring in the crowd.**

<img src="images/q4_rating_vs_votes.png" width="560" alt="Rating vs votes">

### 5. What's the average rating for each type?
"Other" is highest (3.91) and Dining is lowest (3.57). The type people use most is the one they rate lowest.

<img src="images/q5_avg_rating_by_type.png" width="560" alt="Average rating by type">

### 6. Which restaurant type is most common?
Dining, with 110 of 148 listings (74.3%).

<img src="images/q6_restaurants_by_type.png" width="560" alt="Restaurants by type">

### 7. What ratings are most common?
Most restaurants sit between 3.2 and 4.2 (124 of 148), peaking at 3.8 to 4.0.

<img src="images/q7_rating_distribution.png" width="560" alt="Rating distribution">

### 8. Which type costs the most for two people?
Buffet (about 671) is dearest and Dining (about 357) is cheapest. Cost and rating line up with each other here.

<img src="images/q8_avg_cost_by_type.png" width="560" alt="Average cost by type">

### 9. Online or offline: which mode do the ratings favour?
Offline-only restaurants are the bigger group (90 vs 58), but restaurants with online ordering are rated clearly higher (mean 3.86 vs 3.49). This is an **association, not proof of cause**: better restaurants may simply be the ones that go online.

<img src="images/q9_rating_by_online_order.png" width="480" alt="Rating by online ordering">

### 10. Which type has the most offline-ordering restaurants?
Dining: 77 offline vs 33 online. Every other type leans online.

<img src="images/q10_order_mode_by_type.png" width="560" alt="Ordering mode by type">

---

## 🧹 Data cleaning

- Converted `rate` from text like `"4.1/5"` into a numeric column
- Lowercased column names and renamed `approx_cost(for two people)` to `approx_cost`
- Checked for missing values (none) and duplicate rows (none)

## 📦 Dataset

[`data/zomato_data.csv`](data/zomato_data.csv): 148 rows, 7 columns.

| Column | Meaning |
|---|---|
| `Restaurant Name` | Restaurant name |
| `Online_Order` | Yes / No, whether online ordering is available |
| `Book_Table` | Yes / No, whether table booking is available |
| `Rate` | Customer rating out of 5 |
| `Votes` | Number of customer votes |
| `Approx_Cost(For Two People)` | Approximate cost for two (currency not stated in the data) |
| `Listed_In(Type)` | Buffet, Cafes, Dining or other |

## 🚀 Run it yourself

```bash
# 1. Clone
git clone https://github.com/<your-username>/zomato-eda.git
cd zomato-eda

# 2. Install
pip install -r requirements.txt

# 3. Open the notebook
jupyter notebook notebooks/Zomato_EDA_Project.ipynb

# 4. (Optional) Regenerate every chart in /images
python src/generate_charts.py
```

## 🗂️ Project structure

```
zomato-eda/
├── README.md
├── requirements.txt
├── LICENSE
├── data/
│   └── zomato_data.csv
├── notebooks/
│   └── Zomato_EDA_Project.ipynb    # the full analysis
├── src/
│   └── generate_charts.py          # rebuilds all README charts
└── images/                         # charts used in this README
```

## 🛠️ Tech stack

Python · pandas · NumPy · Matplotlib · Seaborn · Jupyter Notebook

## 💡 What I learned

- Real data is messy even when it looks tidy: ratings stored as text, and a restaurant hiding twice in the top five.
- Averages can mislead. Votes are so skewed (mean 264.8, median 43.5) that a couple of restaurants shape every total.
- A pattern is not a cause. Online ordering lines up with better ratings, but this data can't say which drives which.

## ⚠️ Limitations

- Small sample: only 148 restaurants, with just 8 in "Other" and 7 in Buffet, so those averages are unstable.
- Onesta is counted under two types, so its 2,556 votes show up in both totals.
- No statistical significance tests were run, so the comparisons are descriptive.

## 🔭 What's next

- [ ] Run significance tests (online vs offline ratings)
- [ ] Deduplicate restaurants that appear under more than one type
- [ ] Build a Power BI / Excel dashboard version of these findings
- [ ] Repeat the analysis in SQL

## 📬 Let's connect

- 🌐 **Classmate AI:** [classmateai.in](https://classmateai.in)
- 💼 **LinkedIn:** [add your link here]
- 🐙 **GitHub:** [@your-username](https://github.com/your-username)

If this project helped you, a ⭐ on the repo means a lot.

---

<div align="center">Made with ☕ and curiosity by <b>Abhinav</b></div>
