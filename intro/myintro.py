from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    # 表示したい自己紹介の内容
    name = "服部悠介"
    house = "京都市伏見区"
    birth = "2006年6月8日"
    likes = ["登山", "天下一品", "ワンピース"]
    return render_template('myintro.html', name=name, likes=likes,house=house,birth=birth)

if __name__ == '__main__':
    from flask import Flask, render_template

    app = Flask(__name__)

    @app.route('/')
    def home():
        name = "服部悠介"
        bio = "京都出身　2006年6月8日生　A型　"
        hobbies = ["登山", "旅行", "ワンピース"]
        return render_template('myintro.html', name=name, bio=bio, hobbies=hobbies)

    app.run(host='0.0.0.0', port=10000)