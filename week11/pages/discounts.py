# pages/discounts.py — Diagnose: "How do discounts affect profit?"
# Squiggle step 4/5: one level DOWN from products (why do they lose money?) and one
# step UP (how much of the whole business is discounted?). KPI band only for now.
import streamlit as st
from utils import load_data, kpis

df = load_data()
period = f"{df['order_year'].min()}–{df['order_year'].max()}"

discounted = df[df['discount'] > 0]
full_price = df[df['discount'] == 0]
disc, full = kpis(discounted), kpis(full_price)

share_discounted = disc['sales'] / df['sales'].sum()          # share of SALES VALUE sold at a discount
gap = (disc['margin'] - full['margin']) * 100                  # percentage points vs full price
loss_lines = int((df['profit'] < 0).sum())

st.title('How do discounts affect profit?')
st.caption(f'All Superstore order lines, {period}. Discounted lines (discount above 0) '
           f'compared with full-price lines.')

# KPI band: the page's question in three numbers
c1, c2, c3 = st.columns(3)
c1.metric('Sales sold at a discount', f'{share_discounted:.0%}', border=True, height='stretch')
c2.metric('Margin on discounted lines', f"{disc['margin']:.1%}",
          # delta must START with '-' for Streamlit to draw a down arrow
          f'{gap:+.1f} pts vs full-price lines ({full["margin"]:.1%})',
          delta_color='blue' if gap >= 0 else 'orange', border=True, height='stretch')
c3.metric('Loss-making order lines', f'{loss_lines:,}', border=True, height='stretch')
