from flask import Flask
app = Flask(_name_)

@app.route('/')
def home():
    return "<html><head><title>Hello World</title></head><body><h1>Hello World!</h1></body></html>"

if _name_ == '_main_':
    app.run(host='0.0.0.0', port=5000)