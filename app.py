from flask import Flask, render_template

app = Flask(__name__)

@app.route('/play')
def play():
    return render_template('index.html')
@app.route('/play/<int:x>')
def home(x):
    count=x
    return render_template('index2.html', count=count)
@app.route('/play/<int:x>/<color>')
def homez(x, color):
    count=x
    color=color
    return render_template('index3.html', count=count,color=color)
if __name__ == '__main__':
    app.run(debug=True)