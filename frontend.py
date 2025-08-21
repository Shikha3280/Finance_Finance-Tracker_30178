import streamlit as st
from backend import AadhaarDB

# Initialize database connection
db = AadhaarDB()

st.title("Aadhaar Management System")

# Function to display a form for adding a new citizen
def show_enrollment_form():
    st.header("Enrollment Management")
    st.subheader("Add New Citizen")
    with st.form("enrollment_form"):
        name = st.text_input("Name")
        dob = st.date_input("Date of Birth")
        gender = st.selectbox("Gender", ["Male", "Female", "Other"])
        address = st.text_area("Address")
        biometric_id = st.text_input("Biometric ID (e.g., fingerprint hash)")
        submitted = st.form_submit_button("Enroll Citizen")

        if submitted:
            result = db.create_citizen(name, dob, gender, address, biometric_id)
            st.success(result)
            st.warning("Note: A de-duplication conflict is handled automatically. If a record with the same biometric ID exists, enrollment will fail.")

    st.subheader("Update Citizen Address")
    with st.form("update_form"):
        aadhaar_id = st.number_input("Aadhaar ID", min_value=1)
        new_address = st.text_area("New Address")
        update_submitted = st.form_submit_button("Update Address")
        
        if update_submitted:
            result = db.update_citizen_address(aadhaar_id, new_address)
            st.success(result)

# Function to display the authentication form
def show_authentication_form():
    st.header("Authentication and Verification")
    with st.form("authentication_form"):
        aadhaar_id = st.number_input("Aadhaar ID", min_value=1)
        biometric_id = st.text_input("Submitted Biometric ID")
        authenticate_submitted = st.form_submit_button("Authenticate")

        if authenticate_submitted:
            status = db.authenticate_biometric_id(aadhaar_id, biometric_id)
            if status == "SUCCESSFUL":
                st.success("Authentication Successful!")
                # eKYC function: retrieve and display demographic info
                citizen_info = db.read_citizen(aadhaar_id)
                if citizen_info:
                    st.subheader("eKYC Data")
                    st.write(f"**Name:** {citizen_info[1]}")
                    st.write(f"**Date of Birth:** {citizen_info[2]}")
                    st.write(f"**Gender:** {citizen_info[3]}")
                    st.write(f"**Address:** {citizen_info[4]}")
            else:
                st.error("Authentication Failed.")

# Function to display the dashboard and insights
def show_dashboard():
    st.header("Reporting and Analytics Dashboard")

    # Business Insights Section
    st.subheader("Business Insights")
    insights = db.get_insights()
    if isinstance(insights, dict):
        col1, col2 = st.columns(2)
        with col1:
            st.metric(label="Total Enrolled Citizens", value=insights.get('total_enrolled_citizens', 0))
            st.metric(label="Successful Authentications", value=insights.get('successful_auth_count', 0))
        with col2:
            st.metric(label="Total Authentication Attempts", value=insights.get('total_auth_attempts', 0))
            st.metric(label="Failed Authentications", value=insights.get('failed_auth_count', 0))
        
        # Simple alert logic
        if insights.get('total_auth_attempts', 0) > 0 and insights.get('failed_auth_count', 0) / insights.get('total_auth_attempts', 1) > 0.5:
            st.warning("Alert: High rate of failed authentication attempts detected!")

    st.subheader("Recent Authentication Log")
    log_data = db.get_recent_authentication_log()
    if log_data:
        st.table(log_data)
    else:
        st.info("No authentication attempts logged yet.")

# Navigation
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Enrollment", "Authentication", "Dashboard"])

if page == "Enrollment":
    show_enrollment_form()
elif page == "Authentication":
    show_authentication_form()
elif page == "Dashboard":
    show_dashboard()