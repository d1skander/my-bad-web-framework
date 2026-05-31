from main import Template, Server


template = Template('templates')


app = Server(hostname="localhost", port=5656)


@app.route("/index")
def index():
    return template.page_template("index")


if __name__ == "__main__":
    app.run(listen=10)