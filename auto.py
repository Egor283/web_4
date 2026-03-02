from flask import Flask, render_template

app = Flask(__name__)

@app.route('/<title>')
@app.route('/index/<title>')
def index(title):
    return render_template('base.html', title=title)

@app.route("/trening/<prof>")
def training(prof):
    return render_template('trening.html', prof=prof.lower())

@app.route("/list_prof/<list>")
def prof_list(list):
    mars_mission_professions = [
        # Экипаж и управление
        "Командир экипажа",
        "Пилот спускаемого аппарата",
        "Специалист по стыковке и орбитальным операциям",
        "Оператор связи с Землей",

        # Инженеры и техники (самая многочисленная группа)
        "Бортинженер (системы жизнеобеспечения)",
        "Инженер-энергетик (солнечные батареи, ядерный реактор)",
        "Специалист по робототехнике и дронам",
        "Инженер-механик (ремонт роверов и скафандров)",
        "Инженер-строитель (развертывание модулей из реголита)",
        "Специалист по 3D-печати (запчасти и инструменты)",

        # Научный состав
        "Планетарный геолог (поиск воды и минералов)",
        "Астробиолог (поиск следов жизни)",
        "Специалист по атмосфере Марса (метеоролог)",
        "Медик-хирург (врач широкого профиля)",
        "Биолог (эксперименты с растениями в теплице)",

        # Психология и человеческий фактор
        "Психолог (поддержание морального духа)",
        "Специалист по физической подготовке (тренер в невесомости/1/3 g)",

        # Логистика и выживание
        "Шеф-повар по космическому питанию (агроном-диетолог)",
        "Специалист по утилизации отходов (замкнутый цикл)",
        "Грузовой координатор (учет ресурсов)"
    ]
    return render_template('prof_list.html', list=list.lower(), profs=mars_mission_professions)

@app.route('/answer')
@app.route('/auto_answer')
def auto():
    profile = {}
    profile['title'] = "Анкета"
    profile['surname'] = "Васильев"
    profile['name'] = "Вася"
    profile['education'] = "Магистратура"
    profile['profession'] = "Инженер"
    profile['sex'] = "Мужской"
    profile['motivation'] = "Я готов остатся на Марсе"
    profile['ready'] = "Yes"
    return render_template("auto_answer.html", **profile)


if __name__ == '__main__':
    app.run(port=8080, host='127.0.0.1')