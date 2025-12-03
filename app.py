"""
app.py
Simple Gradio web UI to classify messages using saved artifacts.
Usage:
    python app.py
Then open the provided Gradio URL (or use share=True in launch to get a public link).
"""
import os
import joblib
import gradio as gr

MODEL_PATH = os.path.join("models", "spam_model.joblib")
VECT_PATH = os.path.join("models", "vectorizer.joblib")

def classify_message(message: str):
    if message is None:
        return "Please enter a message."
    if not os.path.exists(MODEL_PATH) or not os.path.exists(VECT_PATH):
        return "Model or vectorizer not found. Please run 'python train.py' to train artifacts."
    model = joblib.load(MODEL_PATH)
    vect = joblib.load(VECT_PATH)
    X = vect.transform([message])
    pred = model.predict(X)[0]
    return "Spam" if pred == 1 else "Not Spam"

iface = gr.Interface(
    fn=classify_message,
    inputs=gr.Textbox(lines=4, placeholder="Enter SMS/text message here..."),
    outputs="text",
    title="Spam Message Classifier",
    description="Demo: Multinomial Naive Bayes + CountVectorizer"
)

if __name__ == "__main__":
    # If deploying on a remote host you may want: iface.launch(server_name='0.0.0.0', server_port=7860)

   iface.launch()

    # iface.launch(share=True)
