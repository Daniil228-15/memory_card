import random
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QApplication, QRadioButton, QPushButton,
    QLabel, QWidget, QVBoxLayout, QHBoxLayout, 
    QGroupBox, QButtonGroup
)


class Question():
    def __init__(self, question, answer_1, answer_2, answer_3, answer_4, right_answer):
        self.question = question
        self.answers = [answer_1, answer_2, answer_3, answer_4]
        self.right_answer = right_answer


def show_result():
    answer_box.hide()
    checked_button = buttons_group.checkedButton()
    if checked_button.text() == right_answer_label.text():
        result_label.setText('Верно!')
        global score
        score += 1
    else:
        result_label.setText('НЕ ВЕРНО!')
    buttons_group.setExclusive(False)
    checked_button.setChecked(False)
    buttons_group.setExclusive(True)

    result_box.show()
    if len(question_nums) == 0:
        ok_button.setText('Перейти к результатам')
    else:
        ok_button.setText('Следующий вопрос')


def show_question():
    ask_question()
    answer_box.show()
    result_box.hide()
    ok_button.setText('Ответить')


def button_clicked():
    if ok_button.text() == 'Ответить':
        show_result()
    elif ok_button.text() == 'Следующий вопрос':
        show_question()
    elif ok_button.text() == 'Перейти к результатам':
        global score
        question_label.hide()
        results = 'Правильных ответов: ' + str(score)
        result_label.setText('Поздравляем! Вы ответили на все вопросы')
        additional_label.setText(results)
        rating = round(score / len(questions) * 100, 2)
        right_answer_label.setText('Итоговый рейтинг: ' + str(rating) + ' %')
        ok_button.setText('Завершить тест')
    elif ok_button.text() == 'Завершить тест':
        main_window.close()

def ask_question():
    rand_num = random.randint(0, len(question_nums) - 1)
    rand_num = question_nums.pop(rand_num)
    rand_question = questions[rand_num]
    random.shuffle(rand_question.answers)
    question_label.setText(rand_question.question)
    answer_button_1.setText(rand_question.answers[0])
    answer_button_2.setText(rand_question.answers[1])
    answer_button_3.setText(rand_question.answers[2])
    answer_button_4.setText(rand_question.answers[3])
    right_answer_label.setText(rand_question.right_answer)

questions = [
    Question('Какого цвета крокодил?', 
    'красный', 'серо-зелёный', 'белый', 'тёмно-зелёный', 'тёмно-зелёный'),
    Question('Какого года Иван IV пришёл на пристол', '1547', '1666', '1530', '1584', '1547'),
    Question('В каком году распался СССР?', '2000', '1995', '1991', '1986', '1991'),
    Question('Что мощнее ryzen 5 5600 или i5 12400f? ', '5 5600 мощнее', 'i5 12400f мощнее', 'никто не мощнее', 'они одинаковы', 'они одинаковы'),
    Question('Кем был Элвис Пресли?', 'певцом', 'художником', 'артистом', 'монтажором', 'певцом')
]

question_nums = list(range(len(questions)))
score = 0

app = QApplication([])
main_window = QWidget()
main_window.setWindowTitle('Memory Card')
main_window.resize(500, 400)

main_v_line = QVBoxLayout()
bottom_h_line = QHBoxLayout()

answer_box = QGroupBox("Варианты ответов")
result_box = QGroupBox("Результат")
result_box.hide()


answer_h_line = QHBoxLayout()
answer_v_line_1 = QVBoxLayout()
answer_v_line_2 = QVBoxLayout()
result_v_line = QVBoxLayout()

question_label = QLabel("Текст вопроса")
answer_button_1 = QRadioButton("Вариант 1")
answer_button_2 = QRadioButton("Вариант 2")
answer_button_3 = QRadioButton("Вариант 3")
answer_button_4 = QRadioButton("Вариант 4")
ok_button = QPushButton('Ответить')
result_label = QLabel('Вердикт')
additional_label = QLabel('Верный ответ:')
right_answer_label = QLabel('Верный ответ')

buttons_group = QButtonGroup()
buttons_group.addButton(answer_button_1, 1)
buttons_group.addButton(answer_button_2, 2)
buttons_group.addButton(answer_button_3, 3)
buttons_group.addButton(answer_button_4, 4)

answer_v_line_1.addWidget(answer_button_1, alignment=Qt.AlignCenter)
answer_v_line_1.addWidget(answer_button_2, alignment=Qt.AlignCenter)
answer_v_line_2.addWidget(answer_button_3, alignment=Qt.AlignCenter)
answer_v_line_2.addWidget(answer_button_4, alignment=Qt.AlignCenter)
answer_h_line.addLayout(answer_v_line_1)
answer_h_line.addLayout(answer_v_line_2)
answer_box.setLayout(answer_h_line)

result_v_line.addWidget(result_label, alignment=Qt.AlignCenter)
result_v_line.addWidget(additional_label, alignment=Qt.AlignCenter)
result_v_line.addWidget(right_answer_label, alignment=Qt.AlignCenter)
result_box.setLayout(result_v_line)

main_v_line.addWidget(question_label, alignment=Qt.AlignCenter, stretch=2)
main_v_line.addStretch(1)
main_v_line.addWidget(answer_box, stretch=3)
main_v_line.addWidget(result_box, stretch=3)
main_v_line.addStretch(2)
bottom_h_line.addWidget(ok_button)
main_v_line.addLayout(bottom_h_line)

main_window.setLayout(main_v_line)

ok_button.clicked.connect(button_clicked)

ask_question()

main_window.show()
app.exec_()