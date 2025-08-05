import gradio as gr
from chatbot import chatbot_response
from utils.pdf_export import export_news_to_pdf

def run_bot(user_input, style):
    try:
        return chatbot_response(user_input, style)
    except Exception as e:
        return f"⚠️ Error: {str(e)}"

def export_pdf_btn(user_input, style):
    report = chatbot_response(user_input, style)
    file_path = export_news_to_pdf([report])
    return file_path

with gr.Blocks(theme=gr.themes.Soft()) as demo:
    gr.Markdown("## 📢 Real-Time Company News Bot — Hackathon Edition")
    with gr.Row():
        with gr.Column():
            user_input = gr.Textbox(label="Enter your query (e.g., Tesla vs BYD latest EV news)")
            style = gr.Dropdown(["Formal", "Casual", "Bullet Points"], value="Formal", label="Output Style")
            submit_btn = gr.Button("Submit")
            export_btn = gr.Button("Export to PDF")
        with gr.Column():
            output_box = gr.Markdown()
            pdf_file = gr.File(label="Download PDF")

    submit_btn.click(run_bot, [user_input, style], output_box)
    export_btn.click(export_pdf_btn, [user_input, style], pdf_file)

demo.launch()
