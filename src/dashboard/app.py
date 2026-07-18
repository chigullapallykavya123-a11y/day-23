import streamlit as st

# Set page config: wide layout, expanded sidebar by default
st.set_page_config(
    page_title="Nifty 100 Analytics",
    layout="wide",
    initial_sidebar_state="expanded"
)

def main():
    st.title("📈 Nifty 100 Financial Analytics Dashboard")
    st.markdown("---")
    
    st.info(
        "👋 Welcome! Please use the left sidebar navigation panel to switch between the "
        "**Home Screen** (Market Overview) and individual **Company Profiles**."
    )
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("System Status")
        st.success("Application structures and multi-page configurations are fully operational.")
        
    with col2:
        st.subheader("Navigation Shortcut")
        st.write("👈 Click on **01 home** or **02 profile** listed under the pages section in your sidebar.")

if __name__ == "__main__":
    main()