from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QRadioButton, QPushButton, QVBoxLayout, QHBoxLayout, QGroupBox, QButtonGroup
from random import randint

class Question():
    def __init__(self, question, right_answer, wrong1, wrong2, wrong3):
        self.question = question
        self.right_answer = right_answer
        self.wrong1 = wrong1
        self.wrong2 = wrong2
        self.wrong3 = wrong3 

easy_questions = []
medium_questions = []
hard_questions = []

easy_questions.append(Question('The state language of Braz', 'Portuguese', 'English', 'Spanish', 'Brazilian'))
easy_questions.append(Question('What color is the sky?', 'Blue', 'Red', 'Green', 'Yellow'))
easy_questions.append(Question('How many days in a week?', '7', '5', '6', '8'))

medium_questions.append(Question('Which color does not appear on the American flag?', 'Green', 'Red', 'White', 'Blue'))
medium_questions.append(Question('What is the capital of France?', 'Paris', 'London', 'Berlin', 'Rome'))
medium_questions.append(Question('Which planet is known as the Red Planet?', 'Mars', 'Venus', 'Earth', 'Jupiter'))

hard_questions.append(Question('A traditional residence of the Yakut people', 'Urasa', 'Yurt', 'Igloo', 'Hut'))
hard_questions.append(Question('What is the chemical symbol for Gold?', 'Au', 'Ag', 'Gd', 'Go'))
hard_questions.append(Question('Who wrote Hamlet?', 'Shakespeare', 'Dickens', 'Hemingway', 'Tolstoy'))

app = QApplication([])
my_win = QWidget()
my_win.setWindowTitle('Memory Card')
my_win.resize(600, 400)

easy_btn = QPushButton("Easy")
medium_btn = QPushButton("Medium")
hard_btn = QPushButton("Hard")

score_label = QLabel("Score: 0")

question = QLabel('Question')

gb_answer = QGroupBox('Answer options')

answer1 = QRadioButton('Answer 1')
answer2 = QRadioButton('Answer 2')
answer3 = QRadioButton('Answer 3')
answer4 = QRadioButton('Answer 4')

button_group = QButtonGroup()
button_group.addButton(answer1)
button_group.addButton(answer2)
button_group.addButton(answer3)
button_group.addButton(answer4)

submit = QPushButton('Answer')

gb_result = QGroupBox('Test result')
result = QLabel('Are you correct or not?')
correct_answer = QLabel('Correct answer')



answer_line1 = QHBoxLayout()
answer_line2 = QHBoxLayout()
answer_layout = QVBoxLayout()
answer_line1.addWidget(answer1)
answer_line1.addWidget(answer2)
answer_line2.addWidget(answer3)
answer_line2.addWidget(answer4)
answer_layout.addLayout(answer_line1)
answer_layout.addLayout(answer_line2)
gb_answer.setLayout(answer_layout)

result_layout = QVBoxLayout()
result_layout.addWidget(result, alignment=Qt.AlignLeft)
result_layout.addWidget(correct_answer, alignment=Qt.AlignCenter)
gb_result.setLayout(result_layout)
gb_result.hide()

main_layout = QVBoxLayout()
main_layout.addLayout(level_layout)
main_layout.addWidget(score_label, alignment=Qt.AlignCenter)
main_layout.addWidget(gb_answer)
main_layout.addWidget(question)
main_layout.addWidget(gb_result)
main_layout.addWidget(submit)


my_win.setLayout(main_layout)

def show_result():
    gb_answer.hide()
    gb_result.show()
    submit.setText('Next question')

def show_question():
    gb_answer.show()
    gb_result.hide()
    submit.setText('Answer')



my_win.show()
app.exec_()