from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    name = "مصطفى اتمان"
    about = "🔥 مطور Python، بحب أتعلم كل جديد في البرمجة "
    skills = ["Python", "HTML", "CSS"]
    social_links = {
        "facebook": "https://facebook.com/",
        "instagram": "https://instagram.com/",
        "gmail": "mailto:mostafa.etman0008@gmail.com",
        "whatsapp": "https://wa.me/201003500770"
    }
    cv_link = "/static/cv.pdf"  # هنحط CV هنا بعدين
    return render_template("index.html", name=name, about=about, skills=skills,
                           social_links=social_links, cv_link=cv_link)

if __name__ == "__main__":
    app.run(debug=True)
