import streamlit as st
import pickle
import re

# Load the model safely
try:
    with open("phishing.pkl", 'rb') as file:
        model = pickle.load(file)
except FileNotFoundError:
    st.error("Model file 'phishing.pkl' not found. Please ensure it is in the same directory.")
    st.stop()
except Exception as e:
    st.error(f"Error loading model: {e}")
    st.stop()

def clean_url(url):
    """
    Remove the http:// or https:// prefix and any trailing slashes.
    The training dataset mainly consists of URLs without these prefixes.
    """
    cleaned_url = re.sub(r'^https?://', '', url)
    cleaned_url = re.sub(r'^www\.', '', cleaned_url)
    cleaned_url = cleaned_url.rstrip('/')
    return cleaned_url

def main():
    st.set_page_config(page_title="Phishing URL Detection", page_icon="🛡️")
    st.title("Phishing URL Detection 🌐")
    st.write("Enter a URL to check if it's Legitimate or a Phishing attempt.")
    
    url = st.text_input("Enter URL:")
    
    if st.button("Predict"):
        if url:
            cleaned_url = clean_url(url)
            try:
                # The model requires a list of strings
                prediction = model.predict([cleaned_url])
                # The model predicts 'bad' for phishing and 'good' for legitimate
                result = 'Phishing' if prediction[0] == 'bad' else 'Legitimate'
                
                if result == 'Phishing':
                    st.error(f"The URL '{url}' is detected as **{result}** 🚫")
                else:
                    st.success(f"The URL '{url}' is detected as **{result}** ✅")
            except Exception as e:
                st.error(f"An error occurred during prediction: {e}")
        else:
            st.warning("Please enter a URL to check.")

if __name__ == "__main__":
    main()
