# GCI FINAL ASSIGNMENT

## EPAC Customer Churn Analysis and Retention Proposal

**Student:** Xyrill Adrienne C. Combes
**Course:** GCI World 2026 Winter  
**Date:** November 28, 2026  

---

## 1. Project Overview

**`EPAC` is a Filipino telecoms company** which collects data relating to customers, their usage and billing and devices. Although EPAC has access to much customer data it does not currently have a machine learning solution in place to predict which customers are most likely to leave the company.

Exploratory Data Analysis is undertaken within this research alongside the construction of machine learning models which aim to predict customer churn. `Client.csv` and `Record.csv` are analysed to investigate the different factors which contribute to customers leaving, such as those relating to customer details, usage, billing and devices.

Data visualisation and statistics are employed to further investigate links between customer related factors and whether individuals `churn`. These results are then utilised to construct classifying models and to determine significant variables when predicting customer churn. Suggestions can also be made as to how EPAC may better retain its customers.

The purpose of this project is to identify customers who may be likely to churn and develop a data-driven business proposal to improve customer retention.

The analysis includes:

- Telecom market analysis
- Data preparation
- Exploratory data analysis
- Machine-learning modelling
- Model evaluation
- Business recommendations

---

## 2. Business Problem

Within the other competitive telecoms sector, EPAC Telecom continues to experience both declining revenues and margins as customers churn; that is, leave and sign up with rival businesses. Reactive marketing approaches such as providing price reductions are frequently ineffective in stemming customer churn and result in inefficient, non-targeted marketing campaigns.

Specifically, this study seeks to address the following core problems:

**Delayed Identification of At-Risk Subscribers:** There is currently no structured process in place which identifies people’s behavioural indicators such as reduced phone / internet use, complaints about bills and/or poor service, in advance of them leaving.

**Inefficient Allocation of Retention Resources:** Without good understanding of risk profiles, companies may waste money on loyalty rewards for those people who would not have left and also fail to target premium customers who are most likely to leave.

**Lack of Actionable Churn Attribution:** It is important that management understands the reasons for varying levels of customer disengagement so that appropriate retention strategies can be developed for each group.

---

## 3. Project Objective

### **General Objective**

Investigate the EPAC customer database to identify key factors that are leading to customers leaving and formulate a machine learning model that can predict which customers are at risk so that appropriate intervention can be made.

### **Specific Objectives**

**1. Analyze Churn Drivers and Customer Segments:** Investigate how customers engage with and pay for services, alongside their devices and demographics to ascertain which customer types and signals are most highly correlated to customers leaving.

**2. Develop and Evaluate Predictive Churn Models:** Build, train, and compare supervised machine learning classification models (such as Logistic Regression and Gradient Boosted Decision Trees) to accurately predict individual subscriber churn probabilities.

**3. Identify Key Predictive Features:** Explore a model and assess significance of features to identify key variables affecting a business’ churn prediction.

**4. Recommend Targeted Retention Strategies:** Target high risk customer groups with specific marketing based on the key factors affecting churn and designed to encourage re-engagement, for example through suitable plan adjustment, hardware enhancements and early customer service contact.

---

## 4. Dataset

This project uses two datasets:

### `Client.csv`

Contains customer-level information, such as:

- Customer identifier
- Customer tenure
- Plan or account information
- Demographic information
- Equipment information

### `Record.csv`

Contains customer records related to:

- Usage
- Billing
- Call quality
- Customer churn

The two datasets were joined using:

---

## 5. File Directory and location

GCI-Final-Assignment/
    │
    ├── data/
    │   ├── Client.csv
    │   └── Record.csv
    │
    ├── result/
    │   ├── data/
    │   │    └── **The final csv output placed here**
    │   └── **all of plots will saved here**
    │
    ├── src/
    │   ├── models/
    │   │     └── **stored model files**
    │   └── plots/
    │         └── **stored plot/graph files**
    ├── utils/
    │   └── utils.py
    │
    └── main.py

---

## 6. References and Transparency links
EPAC / GCI Final Assignment project notebook and README (dataset, analysis, model results, recommendations).

• Globe Telecom. Preliminary Prospectus / 9M 2025 disclosures. Average monthly mobile churn: 1.9%. https://www.globe.com.ph/
• Infobip (2023). Revenue Boosting Telco CX Strategies. Customer-experience context. https://www.infobip.com/
• XGBoost documentation. Gradient boosting framework and classifier reference. https://xgboost.readthedocs.io/
• Scikit-learn documentation. LogisticRegression, preprocessing, metrics, train/test split. https://scikit-learn.org/
• AI assistance:
Gemini AI. Main ideas, plotting and suggestions https://gemini.google.com/app/f35074f025e3ee3f
ChatGPT. Document revisions and rechecking/fializing data works https://chatgpt.com/share/6b0da292-daa8-83ec-b460-0f23cb8e07e0
• Github Repository: https://github.com/Adrienne-2005/GCI-Final-Assignment
