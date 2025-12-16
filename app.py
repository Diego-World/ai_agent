from flask import Flask, render_template, request, send_file
from agent import analyze_text
from pdf_generator import generate_pdf

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        text = request.form["text"]

        analysis = analyze_text(text)
        pdf_buffer = generate_pdf(analysis)

        return send_file(
            pdf_buffer,
            as_attachment=True,
            download_name="relatorio.pdf",
            mimetype="application/pdf"
        )

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
