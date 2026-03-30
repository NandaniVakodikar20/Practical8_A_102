from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    pattern1 = []
    pattern2 = []

    if request.method == 'POST':
        symbol = request.form['symbol']
        rows = int(request.form['rows'])

        for i in range(rows, 0, -1):
            pattern1.append(" ".join([symbol]*i))

        for i in range(1, rows+1):
            pattern2.append(" ".join([symbol]*i))

    return render_template('index.html', pattern1=pattern1, pattern2=pattern2)

if __name__ == "__main__":
    app.run(debug=True)