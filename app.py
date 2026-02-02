import requests
import os
import uuid
import gradio as gr

# The complete API endpoint URL for this flow
url = "https://aws-us-east-2.langflow.datastax.com/lf/c943fb71-f602-4064-a05f-cb56f88c7737/api/v1/run/c0099c6e-be42-4bb0-aa74-3bfb41e65ac9"

headers = {
    "X-DataStax-Current-Org": "c55aa8-6258b5dd53af", 
    "Authorization": "Bearer ",
    "Content-Type": "application/json", 
    "Accept": "application/json",
}
# Request payload configuration
def chat_with_langflow(user_input):
    payload = {
        "output_type": "chat",
        "input_type": "chat",
        "input_value": user_input,
        "session_id": str(uuid.uuid4())
    }

    response = requests.post(url, json=payload, headers=headers)
    response.raise_for_status()

    data = response.json()
    return data["outputs"][0]["outputs"][0]["results"]["message"]["data"]["text"]
gr.Interface(
    fn=chat_with_langflow,
    inputs=gr.Textbox(
        label="Ask something",
        placeholder="Ask something..."
    ),
    outputs=gr.Textbox(
        label="Response"
    ),
    title="Langflow Chatbot",
    description="Ask any question and get a response from LangFlow API."
).launch()




