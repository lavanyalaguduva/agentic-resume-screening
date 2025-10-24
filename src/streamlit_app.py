import streamlit as st
import requests

st.title("Resume Screening App")

uploaded_file = st.file_uploader("Upload a resume (PDF)", type="pdf")
if uploaded_file:
    st.write("Resume uploaded successfully!", uploaded_file.name)
    print("Resume uploaded successfully:", uploaded_file.name)
    uploaded_jd = st.file_uploader("Upload Job description (PDF)", type="pdf")

    if uploaded_jd :
        st.write("JD uploaded successfully!", uploaded_jd.name)
        print("JD uploaded successfully:", uploaded_jd.name)

        if st.button("Process Resume"):
            response = requests.post(
                "http://localhost:8000/screening/",
                files={"resume": uploaded_file, "jd": uploaded_jd}
            )
            if response.status_code == 200:
                st.write("Resume processed successfully!")
                response_data = response.json()
                st.write("Candidate Status: ",response_data.get("candidate_status"))
                st.write("Feedback: ", response_data.get("reason"))
                st.write("Skills Matched: ", response_data.get("skill_match_percentage"), "%")
                
            else:
                st.write("Error processing resume:", response.text)
                print("Error processing resume:", response.text)


