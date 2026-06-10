import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Data  Sets Load
df_usage = pd.read_csv('usage-monthly.csv')
df_tools = pd.read_csv('tools.csv')
df_feedback = pd.read_csv('studio-feedback.csv')
df_backlog = pd.read_csv('intake-backlog.csv')

# Clean Strings whitespaces from columns globally
for df in [df_usage, df_tools, df_feedback, df_backlog]:
    df.columns = df.columns.str.strip()

print("--- Data Pipeline Engaged Successfully ---\n")

# 2. Data Analysis & Insights Engine

print("## Product Metrics & Strategic Insights ##\n")

#Calculate Conversion Ratio: Active Studios vs Total Installs.
print("--- 1. Tools Usage & Conversion (Active / Installed) ---")

# Avoid division by zero by filtering out tools with 0 installs
df_tools['conversion_rate'] = df_tools.apply(
    lambda row: row['active_studios_30d'] / row['studios_installed'] if row['studios_installed'] > 0 else 0, 
    axis=1
)

# Sort by conversion rate descending to see top performing tools first
usage_conversion = df_tools[['tool_id', 'name', 'studios_installed', 'active_studios_30d', 'conversion_rate']].sort_values(by='conversion_rate', ascending=False)

print(usage_conversion.to_string(index=False))

print("\n")

print("--- 2. Top Tools by CSAT (Customer Satisfaction) ---")

# Sort tools by CSAT score. (Scale is 1 to 5)
top_csat = df_tools[['tool_id', 'name', 'csat_1to5']].sort_values(by='csat_1to5', ascending=False)
print(top_csat.to_string(index=False))

print("\n")

# 3.Highest Ticket Volume & Churn Risk (Relational Analysis)

print("--- 3. Ticket Volume & Churn Risk Qualitative Analysis ---")

# Step A: Identify top tools by quantitative support tickets
high_tickets = df_tools[['tool_id', 'name', 'support_tickets_30d', 'retention_week4_pct']].sort_values(by='support_tickets_30d', ascending=False)
print("Top Tools by Ticket Volume & Wk-4 Retention:")
print(high_tickets.to_string(index=False))
print("\n")


# Step B: Relational Join with feedback to grab qualitative context for the at-risk tools
# Merge the tool names into the feedback dataframe for easier reading
df_feedback_named = pd.merge(df_feedback, df_tools[['tool_id', 'name']], on='tool_id', how='left')

# Filter for Negative/Critical sentiment to isolate "Why" things might be churning
negative_feedback = df_feedback_named[df_feedback_named['sentiment'].str.lower() == 'negative'][['name', 'studio', 'quote']]
print("Critical Studio Feedback Context (Potential Churn Indicators):")
print(negative_feedback.to_string(index=False))
print("\n")

# 4. Revenue Generation Potential
# No explicit revenue values
# Value Delivery = Active Studios * Deploys per Active Studio (Overall Platform Production Volume) -> Proxy Metric

print("--- 4. Value/Revenue Drivers Proxy (Active Studios x Monthly Deploys) ---")

df_tools['monthly_production_value_proxy'] = df_tools['active_studios_30d'] * df_tools['deploys_per_active_studio_mo']
revenue_drivers = df_tools[['tool_id', 'name', 'monthly_production_value_proxy']].sort_values(by='monthly_production_value_proxy', ascending=False)
print(revenue_drivers.to_string(index=False))
print("\n")

# 5. Margin Optimization
# Identify if a tool is costing more than the value it yields

print("--- 5. Top Tools by Monthly Infrastructure Cost ---")

infra_costs = df_tools[['tool_id', 'name', 'infra_cost_usd_mo']].sort_values(by='infra_cost_usd_mo', ascending=False)
print(infra_costs.to_string(index=False))
print("\n")


# 6. Product Backlog Prioritization via RICE Scoring
# Data-backed roadmap decisions.
print("--- 6. Product Backlog Prioritized by RICE Score ---")

# Calculate the RICE score for each item in the intake backlog
df_backlog['rice_score'] = (
    df_backlog['reach_studios'] * df_backlog['impact_0_25to3'] * (df_backlog['confidence_pct'] / 100)  # Converting percentage (e.g. 80) to decimal format (0.8)
) / df_backlog['effort_person_weeks']

#Sort backlog by the highest RICE score
prioritized_backlog = df_backlog[['request_id', 'title', 'rice_score', 'effort_person_weeks']].sort_values(by='rice_score', ascending=False)
print(prioritized_backlog.to_string(index=False))
print("\n--- End of Armory Insights Engine Output ---")

# #7 . Markdown Report
# Generate the complete markdown text structure dynamically
markdown_content = f"""# 🛡️ The Armory: Strategic Insights Report

## 1. Top Backlog Items (RICE Score)
{prioritized_backlog.head(5).to_markdown(index=False)}

## 2. Tool Performance Metrics
{usage_conversion[['name', 'conversion_rate', 'active_studios_30d']].to_markdown(index=False)}

## 3. High Risk Tools (Low Retention/High Tickets)
{high_tickets.head(3).to_markdown(index=False)}
"""

# Write the entire string out to the file in one seamless drop
with open('ANALYSIS_REPORT.md', 'w', encoding='utf-8') as f:
    f.write(markdown_content)