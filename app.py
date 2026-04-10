import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from resolver import ConflictResolver
import time

# --- Page Config & Styling ---
st.set_page_config(
    page_title="Conflict Resolver Pro",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Glassmorphism and Premium feel
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    
    .main {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }
    
    .stMetric {
        background: rgba(255, 255, 255, 0.2);
        backdrop-filter: blur(10px);
        border-radius: 12px;
        padding: 20px;
        border: 1px solid rgba(255, 255, 255, 0.3);
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05);
    }
    
    .stButton>button {
        background: linear-gradient(90deg, #4f46e5 0%, #7c3aed 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 12px 24px;
        font-weight: 600;
        transition: all 0.3s ease;
        width: 100%;
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(79, 70, 229, 0.3);
    }
    
    .report-card {
        background: white;
        border-radius: 16px;
        padding: 25px;
        filter: drop-shadow(0 10px 8px rgb(0 0 0 / 0.04));
        margin-bottom: 20px;
    }
</style>
""", unsafe_allow_html=True)

# --- Header Section ---
st.title("⚖️ Smart Conflict Resolver Pro")
st.markdown("*Premium Decision Intelligence Service*")
st.divider()

# --- Sidebar Configuration ---
with st.sidebar:
    st.header("⚙️ Global Parameters")
    total_budget = st.number_input("Total Corporate Budget ($)", value=200000.0, step=1000.0, format="%.2f")
    num_depts = st.slider("Number of Departments", 2, 8, 4)
    st.divider()
    st.info("The system uses an **Iterative Water-filling Algorithm** to ensure zero budget wastage and maximum fairness.")

# --- Tabbed Navigation ---
tab1, tab2, tab3 = st.tabs(["📥 Input Workspace", "📊 Allocation Analytics", "🔍 Transparency Log"])

with tab1:
    st.subheader("Departmental Requests")
    st.write("Enter the parameters for each department competing for the budget.")
    
    departments_input = []
    
    # Use nested columns for department inputs
    rows = (num_depts + 1) // 2
    for r in range(rows):
        cols = st.columns(2)
        for c in range(2):
            idx = r * 2 + c
            if idx < num_depts:
                with cols[c]:
                    with st.container():
                        st.markdown(f"#### 🏢 Department {idx+1}")
                        name = st.text_input("Name", value=f"Dept {chr(65+idx)}", key=f"n_{idx}")
                        req = st.number_input("Budget Request", value=60000.0, step=500.0, key=f"r_{idx}")
                        
                        sub_col1, sub_col2, sub_col3 = st.columns(3)
                        with sub_col1:
                            roi = st.slider("ROI", 1, 10, 6, key=f"roi_{idx}", help="Return on Investment potential")
                        with sub_col2:
                            urg = st.slider("Urgency", 1, 10, 5, key=f"urg_{idx}", help="Time-sensitivity")
                        with sub_col3:
                            pref = st.slider("Pref", 1, 5, 3, key=f"p_{idx}", help="Human Preference Weight")
                        
                        departments_input.append({
                            "department": name,
                            "requested_budget": req,
                            "roi": roi,
                            "urgency": urg,
                            "preference_weight": pref
                        })
                        st.divider()

    resolve_btn = st.button("🚀 EXECUTE RESOLUTION")

# --- Logic & Results Processing ---
if resolve_btn:
    with st.spinner("⚖️ Running Fairness Optimization Engine..."):
        time.sleep(1) # Simulate complex calculation for premium feel
        resolver = ConflictResolver(total_budget)
        result = resolver.resolve(departments_input)
    
    if "message" in result:
        st.error(result["message"])
    else:
        df = pd.DataFrame(result["results"])
        
        with tab2:
            st.success("✨ Optimization Complete")
            
            # --- Top-level Metrics ---
            m1, m2, m3 = st.columns(3)
            m1.metric("Total Budget Allocated", f"${df['allocated'].sum():,.2f}")
            m2.metric("System Fairness Score", f"{result['fairness_score']}%")
            
            conflict_ratio = df["requested_budget"].sum() / total_budget
            if conflict_ratio > 1.5:
                m3.markdown('<div class="stMetric" style="border-left: 5px solid #ef4444"><b>Intensity:</b> Critical</div>', unsafe_allow_html=True)
            elif conflict_ratio > 1.0:
                m3.markdown('<div class="stMetric" style="border-left: 5px solid #f59e0b"><b>Intensity:</b> High</div>', unsafe_allow_html=True)
            else:
                m3.markdown('<div class="stMetric" style="border-left: 5px solid #10b981"><b>Intensity:</b> Low</div>', unsafe_allow_html=True)
            
            st.divider()
            
            # --- Visualizations ---
            col_chart1, col_chart2 = st.columns(2)
            
            with col_chart1:
                st.subheader("📈 Requested vs Allocated")
                fig = go.Figure()
                fig.add_trace(go.Bar(name='Requested', x=df['department'], y=df['requested_budget'], marker_color='#c3cfe2'))
                fig.add_trace(go.Bar(name='Allocated', x=df['department'], y=df['allocated'], marker_color='#4f46e5'))
                fig.update_layout(barmode='overlay', template='plotly_white', height=400)
                st.plotly_chart(fig, width='stretch')
            
            with col_chart2:
                st.subheader("😊 Satisfaction Benchmark")
                fig2 = px.bar(df, x='department', y='satisfaction', color='satisfaction', 
                             color_continuous_scale='Viridis', range_y=[0, 100])
                fig2.update_layout(template='plotly_white', height=400)
                st.plotly_chart(fig2, width='stretch')
            
            col_chart3, col_chart4 = st.columns(2)
            
            with col_chart3:
                st.subheader("🏆 Decision Score Distribution")
                fig3 = px.pie(df, values='score', names='department', hole=.3,
                             color_discrete_sequence=px.colors.qualitative.Pastel)
                st.plotly_chart(fig3, width='stretch')
                
            with col_chart4:
                st.subheader("📊 Satisfaction Curve")
                fig4 = px.line(df, x='department', y='satisfaction', markers=True)
                fig4.update_layout(template='plotly_white', height=400)
                st.plotly_chart(fig4, width='stretch')

        with tab3:
            st.subheader("🔍 Fairness Audit Trail")
            st.dataframe(df.sort_values(by="score", ascending=False), width='stretch')
            
            for _, row in df.iterrows():
                with st.expander(f"Audit: {row['department']}"):
                    st.markdown(f"""
                    **Statistical Breakdown:**
                    - **Objective Score:** {row['score']}
                    - **Requested:** ${row['requested_budget']:,.2f}
                    - **Allocated:** ${row['allocated']:,.2f}
                    - **Satisfaction Level:** `{row['satisfaction']}%`
                    
                    *The department received this allocation based on its ROI urgency and weight coefficients relative to the global pool.*
                    """)

else:
    with tab2:
        st.info("👈 Please enter data and click 'Execute Resolution' to see analytics.")
    with tab3:
        st.info("Log will appear here after execution.")
