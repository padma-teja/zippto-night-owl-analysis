ZIPPTO NIGHT OWL
Business Performance Analysis Report
Project: Night-Time Grocery Delivery Performance Analysis
Business: Zippto
Analysis period: 16 weeks
Cities covered: Bengaluru, Mumbai, Gurugram and Hyderabad
Tools: Python, Pandas, Streamlit, CSV, Data Analysis
________________________________________
1. Executive Summary
Zippto introduced midnight–4 AM grocery delivery across four cities eight weeks before the analysis. The objective of this project is to evaluate whether the service is profitable and whether it helps build customer purchasing habits.
The analysis compares night and day orders using GMV, delivery performance, customer repeat rate, refunds, contribution margin and a free-delivery experiment.
The findings indicate that night delivery has promising customer-retention potential, with an 85.72% repeat rate. The free-delivery experiment group also recorded 14.85% more night orders per assigned user than the control group.
However, night delivery currently has a negative contribution margin of ₹24.36 per order, while day delivery generates ₹94.88 per order.
Overall finding: Night delivery encourages repeat usage, but its current operating model needs improvement before expansion.
2. Problem Statement
Zippto's midnight grocery delivery service may be generating additional customer engagement, but its profitability is uncertain.
The CFO is concerned about operating losses, while the Growth team believes night delivery creates customer habits.
This analysis evaluates both perspectives using operational, financial and customer-behaviour metrics to recommend whether Zippto should continue, improve or expand the service.
3. Objectives
•	Measure the overall performance of night delivery.
•	Compare night and day order economics.
•	Calculate contribution margin after operating costs.
•	Identify the city with the weakest night profitability.
•	Evaluate customer repeat behaviour.
•	Measure the impact of free delivery on night orders.
•	Recommend actions to improve profitability.
4. Data Cleaning and Preparation
The supplied dataset contains order information, customers, stores, riders, experiment assignments and operating costs.
The following preparation steps were applied:
1.	Removed duplicate order records.
2.	Excluded test orders.
3.	Standardized city names and spelling variations.
4.	Converted UTC timestamps into Indian Standard Time (IST).
5.	Separated refund records from delivered orders.
6.	Classified orders between night and day periods.
7.	Calculated business metrics using the cleaned data.
Cleaning results:
•	Raw order rows: 340,249
•	Duplicate rows removed: 3,702
•	Cleaned delivered orders across 16 weeks: 316,981
•	Raw UTC-stamped timestamps: 102,224
Night orders are defined as orders placed from 12:00 AM to before 4:00 AM IST.
5. Analysis and Findings
5.1 Net GMV by City
Rank	City	Net GMV
1	Bengaluru	₹3,21,23,771.74
2	Mumbai	₹2,91,64,027.49
3	Gurugram	₹1,70,17,372.66
4	Hyderabad	₹1,68,15,852.52
Bengaluru recorded the highest net GMV, followed by Mumbai.
5.2 Night Order Share
•	Since-launch delivered orders: 173,726
•	Night orders: 29,343
•	Night order share: 16.89%
Night delivery contributes a meaningful share of total orders.
5.3 Average GMV per Order
Period	Average GMV
Night	₹475.08
Day	₹575.30
Night orders have a lower average basket value than day orders.
5.4 On-Time Delivery Performance
Period	On-time delivery
Night	80.31%
Day	66.58%
Night delivery has a higher on-time delivery percentage in the analysed data.
5.5 Contribution Margin
Period	Contribution margin per order
Night	-₹24.36
Day	+₹94.88
Night delivery is currently loss-making per order, whereas day delivery generates a positive contribution.
The night contribution calculation includes rider costs, packaging costs and fixed night-store costs, including store-nights with zero orders.
5.6 City with the Lowest Night Contribution Margin
City	Night contribution per order
Hyderabad	-₹54.67
Gurugram	-₹53.49
Mumbai	-₹12.34
Bengaluru	-₹4.69
Hyderabad has the weakest night contribution margin. Bengaluru is closest to break-even.
5.7 Night Customer Repeat Rate
The night repeat rate is 85.72%.
This indicates that a large proportion of night customers placed repeat orders during the analysed period.
5.8 Refund Rate
Period	Refund rate
Night	2.72%
Day	1.81%
Night orders have a higher refund rate, which should be investigated to identify service-quality or fulfilment issues.
5.9 Free-Delivery Experiment
Group	Night orders per assigned user
Free delivery	0.7467
Control	0.6501
Observed lift: +14.85%
The free-delivery group recorded more night orders per assigned user than the control group.
This is a descriptive result. Statistical significance and confidence intervals were not calculated, so the result should not be treated as conclusive causal evidence.
6. Answers to the 12 Business Questions
No.	Business question	Answer
1	Cleaned delivered orders across 16 weeks	316,981
2	Highest net GMV city since launch	Bengaluru – ₹3,21,23,771.74
3	Night order share	16.89%
4	Night vs day average GMV	₹475.08 vs ₹575.30
5	Night vs day on-time rate	80.31% vs 66.58%
6	Night vs day contribution/order	-₹24.36 vs +₹94.88
7	Most negative city contribution/order	Hyderabad – -₹54.67
8	Night repeat rate	85.72%
9	Night vs day refund rate	2.72% vs 1.81%
10	Duplicate rows removed	3,702
11	Raw UTC-stamped timestamps	102,224
12	Free-delivery experiment lift	+14.85%
7. Recommendations
1.	Start with Bengaluru: It is closest to night break-even and is a suitable city for a controlled improvement pilot.
2.	Improve Hyderabad and Gurugram: Review store coverage, rider deployment and operating costs.
3.	Use targeted incentives: Avoid providing free delivery to every customer. Test targeted promotions and basket-value thresholds.
4.	Reduce refunds: Investigate the higher night refund rate and improve order fulfilment.
5.	Monitor store-night profitability: Track contribution margin for every store-night, including nights with zero orders.
6.	Run a follow-up experiment: Measure profitability as the primary outcome and calculate confidence intervals before making large-scale decisions.
8. Conclusion
The analysis shows that Zippto's night delivery service has potential to build customer habits, but it is not currently profitable.
Night customers demonstrate a strong repeat rate, and the free-delivery experiment group shows a positive difference in orders per assigned user. However, lower average GMV, higher refunds and night operating costs negatively affect contribution margin.
Zippto should focus on improving unit economics through city-specific pilots, better cost management and targeted incentives before expanding night delivery across all cities.
9. Limitations
•	The experiment lift is descriptive and has not been statistically tested.
•	The analysis depends on the accuracy of the supplied dataset.
•	The contribution calculation uses the stated cost assumptions and the analytical treatment of linked refund records.
•	Results should be validated against the company's finance records before final business decisions.

