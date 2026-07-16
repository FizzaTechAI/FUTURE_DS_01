import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

# -----------------------------
# 1. Load and Clean Data
# -----------------------------
df = pd.read_csv("data.csv", encoding="latin1")

# Remove duplicates
df = df.drop_duplicates()

df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'], errors='coerce')

# Drop invalid records
df = df.dropna(subset=['InvoiceDate', 'Description', 'Quantity', 'UnitPrice'])

# Create Revenue column if missing
if 'Revenue' not in df.columns:
    df['Revenue'] = df['Quantity'] * df['UnitPrice']

# -----------------------------
# 2. KPI Metrics
# -----------------------------
total_revenue = df['Revenue'].sum()
total_orders = df['InvoiceNo'].nunique()
avg_order_value = df.groupby('InvoiceNo')['Revenue'].sum().mean()
top_customer = df.groupby('CustomerID')['Revenue'].sum().idxmax()

# -----------------------------
# 3. Analysis
# -----------------------------
# Revenue trends (monthly)
monthly_revenue = df.groupby(df['InvoiceDate'].dt.to_period('M'))['Revenue'].sum().reset_index()
monthly_revenue['InvoiceDate'] = monthly_revenue['InvoiceDate'].astype(str)

# Top-selling products
top_products = df.groupby('Description')['Revenue'].sum().nlargest(10).reset_index()

# Top 5 Products for Beautiful Donut Chart
top_5_products = df.groupby('Description')['Revenue'].sum().nlargest(5).reset_index()

# High-value regions
top_regions = df.groupby('Country')['Revenue'].sum().nlargest(10).reset_index()

# -----------------------------
# 4. Premium Cyberpunk Neon Charts
# -----------------------------
# 1. Revenue Trend (Neon Cyan Line)
trend_chart = px.line(
    monthly_revenue, x='InvoiceDate', y='Revenue', 
    title="📈 Monthly Revenue Trend", template="plotly_dark",
    color_discrete_sequence=['#00f2fe']
)
trend_chart.update_traces(line=dict(width=4, shape='spline'))
trend_chart.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')

# 2. Top Products Bar Chart (Glowing Viridis Scale)
products_chart = px.bar(
    top_products, x='Description', y='Revenue', 
    title="🛍️ Top 10 Products by Revenue", template="plotly_dark",
    color='Revenue', color_continuous_scale='Viridis'
)
products_chart.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')

# 3. Top Regions Bar Chart (Electric Neon Scale)
regions_chart = px.bar(
    top_regions, x='Country', y='Revenue', 
    title="🌍 Top Regions by Revenue", template="plotly_dark",
    color='Revenue', color_continuous_scale='Electric'
)
regions_chart.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')

# 4. Modern Attractive Donut Chart (Perfect Layout & Glow Colors)
donut_chart = px.pie(
    top_5_products, values='Revenue', names='Description', 
    title="🍩 Product Contribution Breakup (Top 5)", template="plotly_dark",
    hole=0.5, color_discrete_sequence=['#00f2fe', '#4facfe', '#f093fb', '#ff758c', '#b5179e']
)
donut_chart.update_traces(textposition='inside', textinfo='percent')
donut_chart.update_layout(
    paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
    legend=dict(orientation="h", yanchor="bottom", y=-0.2, xanchor="center", x=0.5, font=dict(size=10, color="#cbd5e1"))
)

# Safe customer ID display logic
display_customer = str(top_customer).replace('.0','') if pd.notna(top_customer) else "N/A"

# -----------------------------
# 5. Export into Premium Black Theme HTML Layout
# -----------------------------
fig = go.Figure()

# Cleaned Layout without complex f-string formatting to avoid syntax crashes
with open("sales_dashboard.html", "w", encoding="utf-8") as f:
    f.write("""
    <html>
    <head>
        <title>Premium Sales Dashboard</title>
        <style>
            body {{
                background-color: #0b0f19; 
                color: #ffffff; 
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; 
                margin: 0; 
                padding: 30px;
            }}
            .header {{
                text-align: center; 
                padding: 20px; 
                margin-bottom: 30px;
                background: linear-gradient(135deg, #1f2937, #111827);
                border-radius: 15px;
                box-shadow: 0 4px 15px rgba(0,0,0,0.5);
                border: 1px solid #1f2937;
            }}
            .header h1 {{
                margin: 0; 
                font-size: 32px; 
                background: linear-gradient(to right, #00f2fe, #4facfe, #f093fb);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                text-transform: uppercase;
                letter-spacing: 2px;
            }}
            .kpi-container {{
                display: grid; 
                grid-template-columns: repeat(4, 1fr); 
                gap: 20px; 
                margin-bottom: 30px;
            }}
            .kpi-card {{
                background: #161b22; 
                padding: 20px; 
                border-radius: 12px; 
                text-align: center;
                border: 1px solid #30363d;
                box-shadow: 0 4px 10px rgba(0,0,0,0.3);
                position: relative;
            }}
            .kpi-card::after {{
                content: '';
                position: absolute;
                bottom: 0; left: 0; width: 100%; height: 3px;
                background: linear-gradient(90deg, #00f2fe, #f093fb);
            }}
            .kpi-card h3 {{ margin: 0 0 10px 0; color: #8b949e; font-size: 13px; text-transform: uppercase; }}
            .kpi-card p {{ margin: 0; font-size: 24px; font-weight: bold; color: #00f2fe; }}
            .grid-2 {{
                display: grid; 
                grid-template-columns: 1fr 1fr; 
                gap: 25px; 
                margin-top: 25px;
            }}
            .chart-box {{
                background: #161b22; 
                padding: 15px; 
                border-radius: 15px; 
                border: 1px solid #30363d;
                box-shadow: 0 4px 12px rgba(0,0,0,0.4);
            }}
            .insights-card {{
                background: #161b22; 
                padding: 22px; 
                border-radius: 15px; 
                border: 1px solid #30363d;
                box-shadow: 0 0 20px rgba(240, 147, 251, 0.1);
                margin-top: 25px;
            }}
            .insights-card h2 {{ margin-top: 0; color: #f093fb; font-size: 18px; text-transform: uppercase; border-bottom: 1px solid #30363d; padding-bottom: 8px; }}
            .insights-list {{ padding-left: 18px; line-height: 1.8; color: #cbd5e1; font-size: 14px; margin: 0; }}
            .highlight-text {{ color: #00f2fe; font-weight: 600; }}
        </style>
    </head>
    <body>
        <div class="header">
            <h1>🚀 Global Sales Performance Dashboard</h1>
        </div>
        
        <div class="kpi-container">
            <div class="kpi-card"><h3>Total Revenue</h3><p>${:,.2f}</p></div>
            <div class="kpi-card"><h3>Total Orders</h3><p>{:,.0f}</p></div>
            <div class="kpi-card"><h3>Avg Order Value</h3><p>${:,.2f}</p></div>
            <div class="kpi-card"><h3>Top Customer ID</h3><p>#{}</p></div>
        </div>
        
        <div class="grid-2">
            <div class="chart-box">{}</div>
            <div class="chart-box">{}</div>
        </div>
        
        <div class="grid-2">
            <div class="chart-box">{}</div>
            <div class="chart-box">{}</div>
        </div>

        <div class="insights-card">
            <h2>📢 Executive Business Insights & Strategy</h2>
            <ul class="insights-list">
                <li><span class="highlight-text">Forecasting:</span> Align inventory pipelines 3 weeks prior to projected monthly velocity spikes.</li>
                <li><span class="highlight-text">Portfolio Focus:</span> Core high-yield items yield the highest margins. Bundle slower stock with primary anchors.</li>
                <li><span class="highlight-text">Regional Logistics:</span> Deploy targeted distribution hubs in high-density areas to lower fulfillment timelines.</li>
            </ul>
        </div>
    </body>
    </html>
    """.format(
        total_revenue, total_orders, avg_order_value, display_customer,
        trend_chart.to_html(full_html=False, include_plotlyjs='cdn'),
        donut_chart.to_html(full_html=False, include_plotlyjs='cdn'),
        products_chart.to_html(full_html=False, include_plotlyjs='cdn'),
        regions_chart.to_html(full_html=False, include_plotlyjs='cdn')
    ))

print("✅ Original Refined Dashboard generated successfully: sales_dashboard.html")
df.to_csv("cleaned_data.csv", index=False)