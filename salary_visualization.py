import pandas as pd
import plotly.graph_objects as go
import numpy as np

# Generate sample data: years of experience vs salary
np.random.seed(42)
years_experience = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 18, 20, 22, 25])
# Salary increases with experience plus some variation
salary = 30000 + (years_experience * 3500) + np.random.normal(0, 5000, len(years_experience))
salary = np.maximum(salary, 25000)  # Ensure minimum salary

# Create DataFrame
df = pd.DataFrame({
    'Years of Experience': years_experience,
    'Salary (₹)': salary.astype(int)
})

fig = go.Figure()

fig.add_trace(go.Scatter(
    x=df['Years of Experience'],
    y=df['Salary (₹)'],
    mode='markers',
    marker=dict(
        size=10,
        color=df['Years of Experience'],
        colorscale='Viridis',
        showscale=True,
        colorbar=dict(title="Years"),
        line=dict(color='white', width=2)
    ),
    text=[f"Experience: {x} years<br>Salary: ₹{y:,}" 
          for x, y in zip(df['Years of Experience'], df['Salary (₹)'])],
    hovertemplate='%{text}<extra></extra>',
    name='Employees'
))

# Add trend line
z = np.polyfit(df['Years of Experience'], df['Salary (₹)'], 1)
p = np.poly1d(z)
x_trend = np.linspace(df['Years of Experience'].min(), df['Years of Experience'].max(), 100)
y_trend = p(x_trend)

fig.add_trace(go.Scatter(
    x=x_trend,
    y=y_trend,
    mode='lines',
    name='Trend Line',
    line=dict(color='red', width=2, dash='dash')
))

fig.update_layout(
    title={
        'text': 'Relationship between Years of Experience and Salary',
        'x': 0.5,
        'xanchor': 'center',
        'font': {'size': 24}
    },
    xaxis=dict(
        title='Years of Experience',
        showgrid=True,
        gridwidth=1,
        gridcolor='lightgray',
        zeroline=False
    ),
    yaxis=dict(
        title='Salary (₹)',
        showgrid=True,
        gridwidth=1,
        gridcolor='lightgray',
        zeroline=False
    ),
    plot_bgcolor='rgba(240, 240, 240, 0.5)',
    hovermode='closest',
    width=1000,
    height=600,
    font=dict(size=12),
    legend=dict(
        x=0.02,
        y=0.98,
        bgcolor='rgba(255, 255, 255, 0.8)',
        bordercolor='black',
        borderwidth=1
    )
)

output_file = 'salary_experience_scatter.html'
fig.write_html(output_file)
print(f"✓ Visualization saved to '{output_file}'")
print(f"✓ Opening in your default browser...")

import webbrowser
import os

file_path = os.path.abspath(output_file)
webbrowser.open('file://' + file_path)

print("\n=== Data Summary ===")
print(df.to_string(index=False))
print(f"\nCorrelation between experience and salary: {df['Years of Experience'].corr(df['Salary (₹)']):,.4f}")
print(f"Average salary: ₹{df['Salary (₹)'].mean():,.0f}")
print(f"Salary range: ₹{df['Salary (₹)'].min():,} - ₹{df['Salary (₹)'].max():,}")
