import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import io

# Page configuration
st.set_page_config(
    page_title="Streamlit Template App",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
        font-weight: bold;
    }
    
    .metric-container {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
    }
    
    .sidebar-content {
        background-color: #f8f9fa;
        padding: 1rem;
        border-radius: 10px;
        margin-bottom: 1rem;
    }
    
    .upload-section {
        border: 2px dashed #1f77b4;
        border-radius: 10px;
        padding: 2rem;
        text-align: center;
        background-color: #f8f9ff;
        margin: 1rem 0;
    }
    
    .success-message {
        background-color: #d4edda;
        color: #155724;
        padding: 1rem;
        border-radius: 5px;
        border-left: 5px solid #28a745;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

def main():
    # Main header
    st.markdown('<h1 class="main-header">🚀 Streamlit Template Application</h1>', unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.markdown("## 🎛️ Control Panel")
        
        # Navigation
        page = st.selectbox(
            "Choose a page:",
            ["Home", "Data Upload", "Analytics", "Settings"]
        )
        
        st.markdown("---")
        
        # App settings
        st.markdown("### ⚙️ App Settings")
        theme = st.selectbox("Theme", ["Light", "Dark", "Auto"])
        show_code = st.checkbox("Show code examples", value=False)
        
        st.markdown("---")
        
        # Sample data controls
        st.markdown("### 📊 Sample Data")
        sample_size = st.slider("Sample data size", 10, 1000, 100)
        data_type = st.selectbox("Data type", ["Sales", "Weather", "Stock Prices", "Random"])
        
        if st.button("Generate Sample Data"):
            st.session_state.sample_data = generate_sample_data(data_type, sample_size)
            st.success(f"Generated {sample_size} rows of {data_type.lower()} data!")
        
        st.markdown("---")
        
        # Info section
        st.markdown("### ℹ️ About")
        st.info("""
        This is a Streamlit template application featuring:
        - 📁 File upload functionality
        - 📊 Data visualization
        - 🎨 Modern UI design
        - 📱 Responsive layout
        """)

    # Main content area based on page selection
    if page == "Home":
        show_home_page()
    elif page == "Data Upload":
        show_upload_page()
    elif page == "Analytics":
        show_analytics_page()
    elif page == "Settings":
        show_settings_page()

def show_home_page():
    st.markdown("## 🏠 Welcome to the Streamlit Template")
    
    # Key metrics in columns
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="📈 Total Users",
            value="1,234",
            delta="12%"
        )
    
    with col2:
        st.metric(
            label="📊 Data Points",
            value="45.6K",
            delta="5.2%"
        )
    
    with col3:
        st.metric(
            label="🚀 Performance",
            value="98.5%",
            delta="2.1%"
        )
    
    with col4:
        st.metric(
            label="💾 Storage Used",
            value="256 MB",
            delta="-1.2%"
        )
    
    st.markdown("---")
    
    # Feature overview
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🎯 Features")
        features = [
            "✅ File Upload & Processing",
            "✅ Interactive Data Visualization",
            "✅ Responsive Design",
            "✅ Modern UI Components",
            "✅ Real-time Analytics",
            "✅ Export Functionality"
        ]
        for feature in features:
            st.markdown(feature)
    
    with col2:
        st.markdown("### 📊 Sample Visualization")
        # Generate a simple chart
        chart_data = pd.DataFrame(
            np.random.randn(20, 3),
            columns=['A', 'B', 'C']
        )
        st.line_chart(chart_data)
    
    # Quick start section
    st.markdown("### 🚀 Quick Start")
    st.markdown("""
    1. 📁 **Upload your data** using the Data Upload page
    2. 📊 **Explore analytics** in the Analytics section
    3. ⚙️ **Customize settings** to fit your needs
    4. 📈 **Visualize** your data with interactive charts
    """)

def show_upload_page():
    st.markdown("## 📁 Data Upload & Processing")
    
    # File upload section
    st.markdown('<div class="upload-section">', unsafe_allow_html=True)
    uploaded_file = st.file_uploader(
        "Choose a file to upload",
        type=['csv', 'xlsx', 'json', 'txt'],
        help="Supported formats: CSV, Excel, JSON, TXT"
    )
    st.markdown('</div>', unsafe_allow_html=True)
    
    if uploaded_file is not None:
        # Show file details
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("File Name", uploaded_file.name)
        with col2:
            st.metric("File Size", f"{uploaded_file.size:,} bytes")
        with col3:
            st.metric("File Type", uploaded_file.type)
        
        # Process the file
        try:
            if uploaded_file.name.endswith('.csv'):
                df = pd.read_csv(uploaded_file)
                st.session_state.uploaded_data = df
            elif uploaded_file.name.endswith(('.xlsx', '.xls')):
                df = pd.read_excel(uploaded_file)
                st.session_state.uploaded_data = df
            elif uploaded_file.name.endswith('.json'):
                df = pd.read_json(uploaded_file)
                st.session_state.uploaded_data = df
            else:
                # For text files, show content
                content = str(uploaded_file.read(), "utf-8")
                st.text_area("File Content", content, height=300)
                return
            
            st.markdown('<div class="success-message">✅ File uploaded and processed successfully!</div>', unsafe_allow_html=True)
            
            # Show data preview
            st.markdown("### 📊 Data Preview")
            st.dataframe(df.head(10), use_container_width=True)
            
            # Show basic statistics
            col1, col2 = st.columns(2)
            with col1:
                st.markdown("### 📈 Dataset Info")
                st.write(f"**Rows:** {len(df):,}")
                st.write(f"**Columns:** {len(df.columns):,}")
                st.write(f"**Memory Usage:** {df.memory_usage(deep=True).sum():,} bytes")
            
            with col2:
                st.markdown("### 🔍 Column Types")
                st.write(df.dtypes.value_counts())
            
            # Data quality check
            if df.isnull().sum().sum() > 0:
                st.warning(f"⚠️ Found {df.isnull().sum().sum():,} missing values in the dataset")
                
                with st.expander("Show missing values by column"):
                    missing_data = df.isnull().sum()
                    missing_data = missing_data[missing_data > 0]
                    if len(missing_data) > 0:
                        st.bar_chart(missing_data)
            
        except Exception as e:
            st.error(f"Error processing file: {str(e)}")
    
    # Sample data section
    st.markdown("---")
    st.markdown("### 🎲 Or Use Sample Data")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("📊 Sales Data", use_container_width=True):
            st.session_state.uploaded_data = generate_sample_data("Sales", 100)
            st.success("Sales data loaded!")
    
    with col2:
        if st.button("🌤️ Weather Data", use_container_width=True):
            st.session_state.uploaded_data = generate_sample_data("Weather", 100)
            st.success("Weather data loaded!")
    
    with col3:
        if st.button("📈 Stock Data", use_container_width=True):
            st.session_state.uploaded_data = generate_sample_data("Stock Prices", 100)
            st.success("Stock data loaded!")

def show_analytics_page():
    st.markdown("## 📊 Analytics Dashboard")
    
    # Check if data is available
    if 'uploaded_data' not in st.session_state and 'sample_data' not in st.session_state:
        st.warning("⚠️ No data available. Please upload a file or generate sample data first.")
        return
    
    # Get the data
    df = st.session_state.get('uploaded_data', st.session_state.get('sample_data'))
    
    if df is None or df.empty:
        st.warning("⚠️ No data available to analyze.")
        return
    
    # Analytics options
    analysis_type = st.selectbox(
        "Choose analysis type:",
        ["Overview", "Distribution Analysis", "Correlation Analysis", "Time Series"]
    )
    
    if analysis_type == "Overview":
        show_data_overview(df)
    elif analysis_type == "Distribution Analysis":
        show_distribution_analysis(df)
    elif analysis_type == "Correlation Analysis":
        show_correlation_analysis(df)
    elif analysis_type == "Time Series":
        show_time_series_analysis(df)

def show_data_overview(df):
    st.markdown("### 📋 Data Overview")
    
    # Basic statistics
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### 📊 Numerical Summary")
        numeric_columns = df.select_dtypes(include=[np.number]).columns
        if len(numeric_columns) > 0:
            st.dataframe(df[numeric_columns].describe(), use_container_width=True)
        else:
            st.info("No numerical columns found.")
    
    with col2:
        st.markdown("#### 📝 Categorical Summary")
        categorical_columns = df.select_dtypes(include=['object']).columns
        if len(categorical_columns) > 0:
            for col in categorical_columns[:3]:  # Show first 3 categorical columns
                st.write(f"**{col}:** {df[col].nunique()} unique values")
                st.write(df[col].value_counts().head())
        else:
            st.info("No categorical columns found.")

def show_distribution_analysis(df):
    st.markdown("### 📊 Distribution Analysis")
    
    numeric_columns = df.select_dtypes(include=[np.number]).columns
    if len(numeric_columns) == 0:
        st.warning("No numerical columns available for distribution analysis.")
        return
    
    selected_column = st.selectbox("Select column for distribution analysis:", numeric_columns)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Histogram
        fig_hist = px.histogram(df, x=selected_column, nbins=30, title=f"Distribution of {selected_column}")
        st.plotly_chart(fig_hist, use_container_width=True)
    
    with col2:
        # Box plot
        fig_box = px.box(df, y=selected_column, title=f"Box Plot of {selected_column}")
        st.plotly_chart(fig_box, use_container_width=True)

def show_correlation_analysis(df):
    st.markdown("### 🔗 Correlation Analysis")
    
    numeric_columns = df.select_dtypes(include=[np.number]).columns
    if len(numeric_columns) < 2:
        st.warning("Need at least 2 numerical columns for correlation analysis.")
        return
    
    # Correlation matrix
    corr_matrix = df[numeric_columns].corr()
    
    # Heatmap
    fig = px.imshow(corr_matrix, 
                    labels=dict(x="Features", y="Features", color="Correlation"),
                    x=corr_matrix.columns,
                    y=corr_matrix.columns,
                    title="Correlation Matrix Heatmap")
    st.plotly_chart(fig, use_container_width=True)
    
    # Strong correlations
    st.markdown("#### 🔍 Strong Correlations")
    strong_corr = []
    for i in range(len(corr_matrix.columns)):
        for j in range(i+1, len(corr_matrix.columns)):
            corr_val = corr_matrix.iloc[i, j]
            if abs(corr_val) > 0.7:
                strong_corr.append({
                    'Feature 1': corr_matrix.columns[i],
                    'Feature 2': corr_matrix.columns[j],
                    'Correlation': corr_val
                })
    
    if strong_corr:
        st.dataframe(pd.DataFrame(strong_corr), use_container_width=True)
    else:
        st.info("No strong correlations (|r| > 0.7) found.")

def show_time_series_analysis(df):
    st.markdown("### 📈 Time Series Analysis")
    
    # Try to detect date columns
    date_columns = []
    for col in df.columns:
        if df[col].dtype == 'datetime64[ns]' or 'date' in col.lower() or 'time' in col.lower():
            date_columns.append(col)
    
    if not date_columns:
        st.info("No date columns detected. Creating sample time series data...")
        # Create sample time series data
        dates = pd.date_range(start='2023-01-01', periods=len(df), freq='D')
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        if len(numeric_cols) > 0:
            fig = px.line(x=dates, y=df[numeric_cols[0]], title=f"Time Series of {numeric_cols[0]}")
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.warning("No suitable data for time series analysis.")
    else:
        date_col = st.selectbox("Select date column:", date_columns)
        numeric_columns = df.select_dtypes(include=[np.number]).columns
        
        if len(numeric_columns) > 0:
            value_col = st.selectbox("Select value column:", numeric_columns)
            
            # Sort by date
            df_sorted = df.sort_values(date_col)
            
            fig = px.line(df_sorted, x=date_col, y=value_col, title=f"Time Series: {value_col} over {date_col}")
            st.plotly_chart(fig, use_container_width=True)

def show_settings_page():
    st.markdown("## ⚙️ Application Settings")
    
    # App configuration
    st.markdown("### 🎨 Appearance")
    col1, col2 = st.columns(2)
    
    with col1:
        chart_theme = st.selectbox("Chart Theme", ["plotly", "plotly_white", "plotly_dark"])
        show_gridlines = st.checkbox("Show gridlines", value=True)
    
    with col2:
        color_palette = st.selectbox("Color Palette", ["Default", "Viridis", "Plasma", "Cividis"])
        animation_speed = st.slider("Animation Speed", 0.1, 2.0, 1.0, 0.1)
    
    # Data settings
    st.markdown("### 📊 Data Settings")
    col1, col2 = st.columns(2)
    
    with col1:
        max_rows_display = st.number_input("Max rows to display", 1, 10000, 1000)
        auto_detect_types = st.checkbox("Auto-detect data types", value=True)
    
    with col2:
        cache_data = st.checkbox("Cache uploaded data", value=True)
        show_warnings = st.checkbox("Show data quality warnings", value=True)
    
    # Export settings
    st.markdown("### 📤 Export Settings")
    export_format = st.selectbox("Default export format", ["CSV", "Excel", "JSON", "Parquet"])
    
    # Save settings
    if st.button("💾 Save Settings", type="primary"):
        # In a real app, you'd save these to a config file or database
        st.success("Settings saved successfully!")
    
    # Reset to defaults
    if st.button("🔄 Reset to Defaults"):
        st.info("Settings reset to default values!")

def generate_sample_data(data_type, size):
    """Generate sample data based on type"""
    np.random.seed(42)  # For reproducible results
    
    if data_type == "Sales":
        dates = pd.date_range(start='2023-01-01', periods=size, freq='D')
        return pd.DataFrame({
            'Date': dates,
            'Sales': np.random.normal(1000, 200, size).round(2),
            'Customers': np.random.poisson(50, size),
            'Product_Category': np.random.choice(['Electronics', 'Clothing', 'Books', 'Home'], size),
            'Region': np.random.choice(['North', 'South', 'East', 'West'], size)
        })
    
    elif data_type == "Weather":
        dates = pd.date_range(start='2023-01-01', periods=size, freq='D')
        return pd.DataFrame({
            'Date': dates,
            'Temperature': np.random.normal(20, 10, size).round(1),
            'Humidity': np.random.uniform(30, 90, size).round(1),
            'Pressure': np.random.normal(1013, 20, size).round(1),
            'Wind_Speed': np.random.exponential(5, size).round(1),
            'Condition': np.random.choice(['Sunny', 'Cloudy', 'Rainy', 'Snowy'], size)
        })
    
    elif data_type == "Stock Prices":
        dates = pd.date_range(start='2023-01-01', periods=size, freq='D')
        price = 100
        prices = []
        for _ in range(size):
            price += np.random.normal(0, 2)
            prices.append(max(price, 10))  # Ensure positive prices
        
        return pd.DataFrame({
            'Date': dates,
            'Open': prices,
            'High': [p + np.random.uniform(0, 5) for p in prices],
            'Low': [p - np.random.uniform(0, 5) for p in prices],
            'Close': [p + np.random.normal(0, 1) for p in prices],
            'Volume': np.random.poisson(1000000, size)
        })
    
    else:  # Random data
        return pd.DataFrame({
            'A': np.random.randn(size),
            'B': np.random.randn(size),
            'C': np.random.choice(['X', 'Y', 'Z'], size),
            'D': np.random.uniform(0, 100, size)
        })

if __name__ == "__main__":
    main()
