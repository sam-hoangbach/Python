from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import sudo apt install libxcb-xinerama0QApplication, QWidget, QLabel, QRadioButton, QPushButton, QVBoxLayout, QHBoxLayout, QGroupBox, QButtonGroup
from random import randint

app = QApplication([])
my_win = QWidget()
my_win.setWindowTitle('Memory Card')
my_win.resize(600, 400)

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

gd_result = QGroupBox('Test result')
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
gd_result.setLayout(result_layout)
gd_result.hide()

main_layout = QVBoxLayout
main_layout.addWidget(question)
main_layout.addWidget(gd_result)
main_layout.addWidget(submit)


my_win.setLayout(main_layout)

my_win.show()
app.exec_()