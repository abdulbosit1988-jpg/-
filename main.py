from flask import Flask, request

app = Flask(__name__)


# Главная страница с формой
@app.route('/', methods=['GET'])
def home():
    return '''
    <!DOCTYPE html>
    <html lang="ru">
    <head>
        <meta charset="UTF-8">
        <title>Регистрация</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; }
            h1 { color: #333; }
            input { padding: 8px; width: 250px; }
            button { padding: 10px 20px; background: #4CAF50; color: white; border: none; cursor: pointer; }
            button:hover { background: #45a049; }
        </style>
    </head>
    <body>
        <h1>Регистрация</h1>
        <form action="/register" method="post" target="_blank">
            <label for="email">Электронная почта:</label><br>
            <input type="email" id="email" name="email" required placeholder="example@mail.com"><br><br>

            <label for="password">Пароль:</label><br>
            <input type="password" id="password" name="password" required placeholder="••••••••"><br><br>

            <button type="submit">Зарегистрироваться</button>
        </form>
    </body>
    </html>
    '''


# Обработка отправки формы
@app.route('/register', methods=['POST'])
def register():
    email = request.form.get('email', '— не указан —')
    password = request.form.get('password', '— не указан —')

    # Вывод в консоль (это то, что "придёт тебе в Python")
    print("\n" + "=" * 50)
    print("НОВАЯ РЕГИСТРАЦИЯ")
    print(f"Email:   {email}")
    print(f"Пароль:  {password}")
    print("=" * 50 + "\n")

    # Можно сохранить в файл (раскомментируй, если нужно)
    # with open('users.txt', 'a', encoding='utf-8') as f:
    #     f.write(f"{email} | {password}\n")

    # Ответ в новом окне
    return '''
    <!DOCTYPE html>
    <html lang="ru">
    <head><meta charset="UTF-8"><title>Готово!</title></head>
    <body style="font-family:Arial; text-align:center; margin-top:100px;">
        <h1 style="color:green;">Привет!</h1>
        <p>Rfr</p>
    </body>
    </html>
    '''


if __name__ == '__main__':
    app.run(debug=True, port=5000)