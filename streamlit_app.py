import streamlit as streamlit
import requests as requests

#--------------------------------------------------
#app configuration
#--------------------------------------------------

#load secrets from .streamlit/secrets.toml
#never hardcode api tokens in source code
POSTMARK_TOKEN = streamlit.secrets.get("POSTMARK_TOKEN", "")
FROM_EMAIL = streamlit.secrets.get("FROM_EMAIL", "")
TO_EMAIL = streamlit.secrets.get("TO_EMAIL", "")

#postmark email endpoint
url = "https://api.postmarkapp.com/email"

#http headers required by postmark api
headers = {
    "Accept": "application/json",
    "Content-Type": "application/json",
    "X-Postmark-Server-Token": POSTMARK_TOKEN
}

#--------------------------------------------------
#streamlit ui
#--------------------------------------------------

#page title
streamlit.title("email to self")

#use a form so inputs submit together
with streamlit.form("email_form"):
    #input for email subject
    subject = streamlit.text_input(
        "subject",
        value="postmark streamlit email"
    )

    #multiline input for email body
    text_body = streamlit.text_area(
        "message",
        height=200,
        placeholder="type your message here..."
    )

    #submit button
    submitted = streamlit.form_submit_button("send email")

#--------------------------------------------------
#form submission logic
#--------------------------------------------------

if submitted:
    #check that secrets exist
    if not POSTMARK_TOKEN or not FROM_EMAIL or not TO_EMAIL:
        streamlit.error(
            "missing secrets: POSTMARK_TOKEN, FROM_EMAIL, TO_EMAIL"
        )

    #check that user entered text
    elif not subject.strip() or not text_body.strip():
        streamlit.error(
            "subject and message cannot be empty"
        )

    else:
        #build postmark payload
        data = {
            "From": FROM_EMAIL,
            "To": TO_EMAIL,
            "Subject": subject.strip(),
            "TextBody": text_body.strip()
        }

        try:
            #send postmark request
            response = requests.post(
                url,
                headers=headers,
                json=data,
                timeout=20
            )

            #postmark returns 200 on success
            if response.status_code == 200:
                streamlit.success("email sent successfully")
            else:
                streamlit.error(
                    f"failed ({response.status_code}): {response.text}"
                )

        #catch network or api errors
        except Exception as e:
            streamlit.error(f"request error: {e}")
