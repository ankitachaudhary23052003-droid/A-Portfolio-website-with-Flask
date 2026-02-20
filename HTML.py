from flask import Flask, request, render_template_string

app = Flask(__name__)

# Home Page
@app.route('/')
def home():
    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>My Portfolio</title>
        <style>
            body {
                font-family: Arial;
                text-align: center;
                background-color: #f2f2f2;
            }
            h1 { color: #333; }
            a {
                text-decoration: none;
                color: blue;
                font-weight: bold;
            }
            form input, textarea {
                width: 250px;
                padding: 5px;
                margin: 5px;
            }
        </style>
    </head>
    <body>
        <h1>Welcome to My Portfolio</h1>
        <h2>Hello, I am Ankita</h2>
        <p>I am a Python and Flask Developer.</p>
        <a href="/contact">Contact Me</a>
    </body>
    </html>
    """
    return render_template_string(html)

# Contact Page
@app.route('/contact', methods=['GET', 'POST'])
def contact():
    message = ""
    if request.method == "POST":
        name = request.form['name']
        message = f"Thank you {name}! Your message has been received."

    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Contact</title>
        <style>
            body {
                font-family: Arial;
                text-align: center;
                background-color: #f2f2f2;
            }
            form input, textarea {
                width: 250px;
                padding: 5px;
                margin: 5px;
            }
        </style>
    </head>
    <body>
        <h1>Contact Form</h1>
        <form method="POST">
            <input type="text" name="name" placeholder="Your Name" required><br>
            <input type="email" name="email" placeholder="Your Email" required><br>
            <textarea name="message" placeholder="Your Message"></textarea><br>
            <button type="submit">Send</button>
        </form>
        <p style="color:green;">""" + message + """</p>
        <a href="/">Back to Home</a>
    </body>
    </html>
    """
    return html

if __name__ == "__main__":
    app.run(debug=True)