# GCI FINAL ASSIGNMENT

## Telecom Customer Churn Analysis and Retention Proposal

## Final Assignment — Telecom

This project analyzes customer data from Company A, an anonymous wireless
telecommunications operator. The goal is to identify customers who are likely
to churn and propose a data-driven customer-retention strategy.

---

## 1. Business Problem

Company A may be losing customers to competitors, but it does not have a
system for identifying customers who are most likely to leave.

This project addresses the following question:

> Which customer characteristics and usage patterns are associated with churn,
> and how can Company A use this information to improve customer retention?

---

## 2. Project Objective

The objectives of this project are to:

- Understand the telecom business context.
- Explore customer demographics, plans, usage, billing, and equipment.
- Identify patterns associated with customer churn.
- Build a machine-learning model to predict churn.
- Evaluate the model using appropriate metrics.
- Recommend a practical customer-retention campaign.

---

## 3. Dataset

The project uses two files:

- `Client.csv`: customer-level account, demographic, plan, and equipment data.
- `Record.csv`: customer usage, billing, call-quality, and churn-related data.

The two files are joined using:

```text
Customer_ID