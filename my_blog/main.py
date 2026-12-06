from flask import Flask

app = Flask(__name__)

@app.route("/")
def lalala():
    return 'Мне этот урок очень понравился, я ошибок почти не делал, мне запомнилось как я обновил свою версию пайтона, '

if __name__ == "__main__":
    app.run(debug=True)