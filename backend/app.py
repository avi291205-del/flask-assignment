from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "<h1>Flask Server Running</h1>"


# Wrapper function
def html_wrapper(content):
    return f"""
    <html>
        <body style='text-align:center; font-family:Arial'>
            {content}
        </body>
    </html>
    """


@app.route('/about')
def about():
    content = """
    <h1>Hello!</h1>
    <h2>I am Avani</h2>

    <img src='https://picsum.photos/300' width='300'>

    <p>This is my custom endpoint.</p>
    """

    return html_wrapper(content)


if __name__ == '__main__':
    app.run(debug=True)