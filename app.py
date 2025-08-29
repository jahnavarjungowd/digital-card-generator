from flask import Flask, render_template, request, send_file, after_this_request
import pdfkit
import os

app = Flask(__name__)

# ✅ Correct wkhtmltopdf path
WKHTMLTOPDF_PATH = r"C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe"
PDFKIT_CONFIG = pdfkit.configuration(wkhtmltopdf=WKHTMLTOPDF_PATH)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        name = request.form["name"]
        title = request.form["title"]
        company = request.form["company"]
        email = request.form["email"]
        phone = request.form["phone"]
        website = request.form["website"]
        theme = request.form["theme"]

        # Render HTML with form data
        rendered_html = render_template(
            "card_template.html",
            name=name,
            title=title,
            company=company,
            email=email,
            phone=phone,
            website=website,
            theme=theme
        )

        pdf_path = os.path.join(os.getcwd(), "visiting_card.pdf")
        
        # Generate PDF
        pdfkit.from_string(rendered_html, pdf_path, configuration=PDFKIT_CONFIG)

        @after_this_request
        def cleanup(response):
            try:
                os.remove(pdf_path)
            except Exception as e:
                print(f"Cleanup error: {e}")
            return response

        return send_file(pdf_path, as_attachment=True, download_name="visiting_card.pdf")

    return render_template("index.html")

if __name__ == "__main__":
    if not os.path.exists(WKHTMLTOPDF_PATH):
        print("❌ wkhtmltopdf not found. Install from: https://wkhtmltopdf.org/downloads.html")
    app.run(debug=True)
