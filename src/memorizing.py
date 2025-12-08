import sys
from PyQt5 import QtWidgets, uic
import sqlite3
from random import sample


class Result(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi('result.ui', self)
        self.con = sqlite3.connect('module.db')
        cur = self.con.cursor()

    def result(self, res, l):
        self.numbers.setText(str(res) + '/' + str(l))
        self.mark.setText(str(res * 100 // l) + "%")


class FirstEasy(QtWidgets.QMainWindow):  # окно с первым простым упражением
    def __init__(self):
        super().__init__()
        uic.loadUi('easymode.ui', self)
        self.con = sqlite3.connect('module.db')
        self.new_round()
        self.btn1.clicked.connect(self.answer)
        self.btn2.clicked.connect(self.answer)
        self.btn3.clicked.connect(self.answer)
        self.btn4.clicked.connect(self.answer)
        self.pushButton.clicked.connect(self.next)

    def skip(self):
        pass

    def new_round(self):  # обновляет базу данных, запускает упражнение и определяет порядок вопросов
        cur = self.con.cursor()
        self.count = 0
        self.ids = [int(i[0]) for i in cur.execute("""SELECT id FROM cards""").fetchall()]
        self.ids = sample(self.ids, len(self.ids))
        self.definitions = [str(i[0]) for i in cur.execute("""SELECT definition FROM cards""").fetchall()]
        if len(self.ids) >= 4:  # для упражнения необходимо хотя бы 4 термина, проверка
            self.next()
        else:
            self.label.setText("Сначала заполните модуль")

    def answer(self):  # реакция кнопок с вариантами ответов на нажатие, проверка ответа
        if len(self.ids) >= 4:
            if str(self.sender().text()) == str(self.definition):
                self.btn1.setStyleSheet("background-color: red")
                self.btn2.setStyleSheet("background-color: red")
                self.btn3.setStyleSheet("background-color: red")
                self.btn4.setStyleSheet("background-color: red")
                self.sender().setStyleSheet("background-color: green")
            else:
                self.sender().setStyleSheet('background-color: red')
        else:
            pass

    def next(self):  # следующий вопрос
        cur = self.con.cursor()
        self.count += 1
        if self.count == len(self.ids):
            self.count -= len(self.ids)
        self.term, self.definition = cur.execute("""SELECT term, definition FROM cards WHERE id = ?""",
                                                      (self.ids[self.count],)).fetchall()[0]
        self.label.setText(str(self.term))
        wrong = self.definitions.copy()
        wrong.remove(str(self.definition))
        self.options = sample(wrong, 3)
        self.options.append(str(self.definition))
        self.options = sample(self.options, len(self.options))
        self.btn1.setStyleSheet('background-color: white')
        self.btn2.setStyleSheet('background-color: white')
        self.btn3.setStyleSheet('background-color: white')
        self.btn4.setStyleSheet('background-color: white')
        self.btn1.setText(self.options[0])
        self.btn2.setText(self.options[1])
        self.btn3.setText(self.options[2])
        self.btn4.setText(self.options[3])


class Exam(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi('easymode.ui', self)
        self.con = sqlite3.connect('module.db')
        self.new_round()
        self.res = Result()
        self.btn1.clicked.connect(self.answer)
        self.btn2.clicked.connect(self.answer)
        self.btn3.clicked.connect(self.answer)
        self.btn4.clicked.connect(self.answer)
        self.pushButton.clicked.connect(self.next)

    def skip(self):
        pass

    def new_round(self):  # обновляет базу данных, запускает упражнение и определяет порядок вопросов
        cur = self.con.cursor()
        self.count = 0
        self.right = 0
        self.ids = [int(i[0]) for i in cur.execute("""SELECT id FROM cards""").fetchall()]
        self.ids = sample(self.ids, len(self.ids))
        self.definitions = [str(i[0]) for i in cur.execute("""SELECT definition FROM cards""").fetchall()]
        if len(self.ids) >= 4:  # для упражнения необходимо хотя бы 4 термина, проверка
            self.next()
        else:
            self.label.setText("Сначала заполните модуль")

    def answer(self):  # реакция кнопок с вариантами ответов на нажатие, проверка ответа
        if len(self.ids) >= 4:
            if str(self.sender().text()) == str(self.definition):
                if self.clicked:
                    pass
                else:
                    self.right += 1
                    self.clicked = True
                self.btn1.setStyleSheet("background-color: red")
                self.btn2.setStyleSheet("background-color: red")
                self.btn3.setStyleSheet("background-color: red")
                self.btn4.setStyleSheet("background-color: red")
                self.sender().setStyleSheet("background-color: green")
            else:
                self.clicked = True
                self.btn1.setStyleSheet("background-color: red")
                self.btn2.setStyleSheet("background-color: red")
                self.btn3.setStyleSheet("background-color: red")
                self.btn4.setStyleSheet("background-color: red")
                if str(self.btn1.text()) == str(self.definition):
                    self.btn1.setStyleSheet("background-color: green")
                if str(self.btn2.text()) == str(self.definition):
                    self.btn2.setStyleSheet("background-color: green")
                if str(self.btn3.text()) == str(self.definition):
                    self.btn3.setStyleSheet("background-color: green")
                if str(self.btn4.text()) == str(self.definition):
                    self.btn4.setStyleSheet("background-color: green")
        else:
            pass

    def next(self):  # следующий вопрос
        cur = self.con.cursor()
        self.clicked = False
        if self.count == len(self.ids):
            self.res.show()
            self.res.result(self.right, len(self.ids))
            self.close()
        else:
            self.term, self.definition = cur.execute("""SELECT term, definition FROM cards WHERE id = ?""",
                                                      (self.ids[self.count],)).fetchall()[0]
            self.label.setText(str(self.term))
            wrong = self.definitions.copy()
            wrong.remove(str(self.definition))
            self.options = sample(wrong, 3)
            self.options.append(str(self.definition))
            self.options = sample(self.options, len(self.options))
            self.btn1.setStyleSheet('background-color: white')
            self.btn2.setStyleSheet('background-color: white')
            self.btn3.setStyleSheet('background-color: white')
            self.btn4.setStyleSheet('background-color: white')
            self.btn1.setText(self.options[0])
            self.btn2.setText(self.options[1])
            self.btn3.setText(self.options[2])
            self.btn4.setText(self.options[3])
            self.count += 1


class SecondEasy(QtWidgets.QMainWindow):  # окно со вторым простым упражнением
    def __init__(self):
        super().__init__()
        uic.loadUi('easymode.ui', self)
        self.con = sqlite3.connect('module.db')
        self.new_round()
        self.btn1.clicked.connect(self.answer)
        self.btn2.clicked.connect(self.answer)
        self.btn3.clicked.connect(self.answer)
        self.btn4.clicked.connect(self.answer)
        self.pushButton.clicked.connect(self.next)

    def answer(self):  # реакция кнопок с вариантами ответов на нажатие, проверка ответа
        if str(self.sender().text()) == str(self.term):
            self.btn1.setStyleSheet("background-color: red")
            self.btn2.setStyleSheet("background-color: red")
            self.btn3.setStyleSheet("background-color: red")
            self.btn4.setStyleSheet("background-color: red")
            self.sender().setStyleSheet("background-color: green")
        else:
            self.sender().setStyleSheet('background-color: red')

    def next(self):  # следующий вопрос
        cur = self.con.cursor()
        self.count += 1
        if self.count == len(self.ids):
            self.count -= len(self.ids)
        self.term, self.definition= cur.execute("""SELECT term, definition FROM cards WHERE id = ?""",
                                                      (self.ids[self.count],)).fetchall()[0]
        self.label.setText(str(self.definition))
        wrong = self.terms.copy()
        wrong.remove(str(self.term))
        self.options = sample(wrong, 3)
        self.options.append(str(self.term))
        self.options = sample(self.options, len(self.options))
        self.btn1.setStyleSheet('background-color: white')
        self.btn2.setStyleSheet('background-color: white')
        self.btn3.setStyleSheet('background-color: white')
        self.btn4.setStyleSheet('background-color: white')
        self.btn1.setText(self.options[0])
        self.btn2.setText(self.options[1])
        self.btn3.setText(self.options[2])
        self.btn4.setText(self.options[3])

    def skip(self):
        pass

    def new_round(self):  # обновляет базу данных, запускает упражнение и заново определяет порядок вопросов
        cur = self.con.cursor()
        self.count = 0
        self.ids = [int(i[0]) for i in cur.execute("""SELECT id FROM cards""").fetchall()]
        self.ids = sample(self.ids, len(self.ids))
        self.terms = [str(i[0]) for i in cur.execute("""SELECT term FROM cards""").fetchall()]
        if len(self.ids) >= 4:
            self.next()
        else:
            self.label.setText("Сначала заполните модуль")
        self.btn1.clicked.connect(self.skip)
        self.btn2.clicked.connect(self.skip)
        self.btn3.clicked.connect(self.skip)
        self.btn4.clicked.connect(self.skip)


class FirstHard(QtWidgets.QMainWindow):  # окно с первым сложным упражнением
    def __init__(self):
        super().__init__()
        uic.loadUi('hardmode.ui', self)
        self.con = sqlite3.connect('module.db')
        self.new_round()
        self.btn_next.clicked.connect(self.next)
        self.btn_ok.clicked.connect(self.ok)

    def skip(self):
        pass

    def next(self):  # следующий вопрос
        self.count += 1
        cur = self.con.cursor()
        if self.count == len(self.ids):
            self.count = 0
        self.term, self.definition = cur.execute("""SELECT term, definition FROM cards WHERE id = ?""",
                                                      (self.ids[self.count],)).fetchall()[0]
        self.answer.setText(str(self.term))
        self.attempt = 3
        self.lbl_attempts.setText(f'Осталось попыток: {self.attempt}')

    def ok(self):  # проверка ответа
        ans = str(self.get_answer.toPlainText())
        if ans == str(self.definition):
            self.answer.setText('Верно!')
        else:
            if self.attempt > 0:
                self.attempt -= 1
                self.lbl_attempts.setText(f'Осталось попыток: {self.attempt}')
                if self.attempt == 0:
                    self.answer.setText(str(self.definition))
                else:
                    self.answer.setText(str(self.term) + '  "' + ans + '" - Неверно')
            else:
                self.answer.setText(str(self.term) + '-' + str(self.definition))
        self.get_answer.setText('')

    def new_round(self):  # обновляет базу данных, запускает упражнение и заново определяет порядок вопросов
        cur = self.con.cursor()
        self.count = 0
        self.ids = [int(i[0]) for i in cur.execute("""SELECT id FROM cards""").fetchall()]
        self.ids = sample(self.ids, len(self.ids))
        if len(self.ids) != 0:
            self.next()
        else:
            self.question.setText("Сначала заполните модуль")
            self.btn_ok.clicked.connect(self.skip)


class SecondHard(QtWidgets.QMainWindow):  # окно со вторым сложным упражнением
    def __init__(self):
        super().__init__()
        uic.loadUi('hardmode.ui', self)
        self.con = sqlite3.connect('module.db')
        self.btn_next.clicked.connect(self.next)
        self.btn_ok.clicked.connect(self.ok)
        self.new_round()

    def next(self):  # следующий вопрос
        cur = self.con.cursor()
        self.count += 1
        if self.count == len(self.ids):
            self.count = 0
        self.term, self.definition = cur.execute("""SELECT term, definition FROM cards WHERE id = ?""",
                                                      (self.ids[self.count],)).fetchall()[0]
        self.answer.setText(str(self.definition))
        self.attempt = 3
        self.lbl_attempts.setText(f'Осталось попыток: {self.attempt}')

    def ok(self):  # проверка ответа
        ans = str(self.get_answer.toPlainText())
        if ans == str(self.term):
            self.answer.setText('Верно!')
        else:
            if self.attempt > 0:
                self.attempt -= 1
                self.lbl_attempts.setText(f'Осталось попыток: {self.attempt}')
                if self.attempt == 0:
                    self.answer.setText(str(self.term))
                else:
                    self.answer.setText(str(self.definition) + '  "' + ans + '" - Неверно')
            else:
                self.answer.setText(str(self.term))
        self.get_answer.setText('')

    def new_round(self):  # обновляет базу данных, запускает упражнение и заново определяет порядок вопросов
        cur = self.con.cursor()
        self.count = 0
        self.ids = [int(i[0]) for i in cur.execute("""SELECT id FROM cards""").fetchall()]
        self.ids = sample(self.ids, len(self.ids))
        if len(self.ids) != 0:
            self.next()
        else:
            self.question.setText("Сначала заполните модуль")


class Exercises(QtWidgets.QMainWindow):  # окно с выбором упражнений
    def __init__(self):
        super().__init__()
        uic.loadUi('exercises.ui', self)
        self.fe = FirstEasy()
        self.fh = FirstHard()
        self.se = SecondEasy()
        self.sh = SecondHard()
        self.start_first.clicked.connect(self.first_exercise)
        self.pushButton_2.clicked.connect(self.second_exercise)

    def first_exercise(self):  # запускает первое упражнение
        i, okBtnPressed = QtWidgets.QInputDialog.getItem(self, "Выберите режим",
                                                         "Выберите уровень сложности",
                                                         ("Простой", "Сложный"),
                                                         0, False)
        if okBtnPressed:
            if i == "Простой":
                self.fe.show()
                self.fe.new_round()
            else:
                self.fh.show()
                self.fh.new_round()

    def second_exercise(self):  # запускает второе упражнение
        i, okBtnPressed = QtWidgets.QInputDialog.getItem(self, "Выберите режим",
                                                         "Выберите уровень сложности",
                                                         ("Простой", "Сложный"),
                                                         0, False)
        if okBtnPressed:
            if i == "Простой":
                self.se.show()
                self.se.new_round()
            else:
                self.sh.show()
                self.sh.new_round()


class Editing(QtWidgets.QMainWindow):  # окно для редактирования модуля
    def __init__(self):
        super().__init__()
        uic.loadUi('edit_module.ui', self)
        self.con = sqlite3.connect('module.db')
        self.show_table()
        self.btn_delete.clicked.connect(self.delete)
        self.btn_add.clicked.connect(self.add)

    def show_table(self):  # обновляет информацию в таблице
        cur = self.con.cursor()
        result = cur.execute("""SELECT * FROM cards""").fetchall()
        self.tableWidget.setRowCount(len(result))
        if len(result) != 0:
            self.tableWidget.setColumnCount(len(result[0]))
            self.titles = [description[0] for description in cur.description]
            for i, elem in enumerate(result):
                for j, val in enumerate(elem):
                    self.tableWidget.setItem(i, j, QtWidgets.QTableWidgetItem(str(val)))

    def delete(self):  # удаление элемента из базы данных с запросом подтверждения
        rows = list(set([i.row() for i in self.tableWidget.selectedItems()]))
        ids = [self.tableWidget.item(i, 0).text() for i in rows]
        valid = QtWidgets.QMessageBox.question(self, '',
                                               "Действительно удалить элемент с id " +
                                               ",".join(ids), QtWidgets.QMessageBox.Yes, QtWidgets.QMessageBox.No)
        if valid == QtWidgets.QMessageBox.Yes:
            cur = self.con.cursor()
            cur.execute("DELETE from cards WHERE ID in (" +
                        ", ".join('?' * len(ids)) + ")", ids)
            self.con.commit()
        self.show_table()

    def add(self):  # добавление элемента в базу данных
        cur = self.con.cursor()
        cur.execute("""INSERT INTO cards(term, definition) VALUES(?, ?)""",
                    (str(self.get_term.toPlainText()), str(self.get_definition.toPlainText())))
        self.con.commit()
        self.show_table()
        self.get_term.setText('')
        self.get_definition.setText('')


class Display(QtWidgets.QMainWindow):  # окно для просмотра модуля
    def __init__(self):
        super().__init__()
        uic.loadUi('show_module.ui', self)
        self.con = sqlite3.connect('module.db')

    def show_table(self):  # обновляет информацию в таблице
        cur = self.con.cursor()
        result = cur.execute("""SELECT * FROM cards""").fetchall()
        self.tableWidget.setRowCount(len(result))
        if len(result) != 0:
            self.tableWidget.setColumnCount(len(result[0]))
            self.titles = [description[0] for description in cur.description]
            for i, elem in enumerate(result):
                for j, val in enumerate(elem):
                    self.tableWidget.setItem(i, j, QtWidgets.QTableWidgetItem(str(val)))


class Memorize(QtWidgets.QMainWindow):  # начальное окно
    def __init__(self):
        super().__init__()
        uic.loadUi('memorizing2.ui', self)
        self.cm = Editing()
        self.sm = Display()
        self.se = Exercises()
        self.ex = Exam()
        self.con = sqlite3.connect("module.db")
        self.btn_edit_module.clicked.connect(self.edit_module)
        self.btn_show_module.clicked.connect(self.show_module)
        self.btn_start_exercises.clicked.connect(self.start_exercises)
        self.pushButton.clicked.connect(self.start_exam)

    def edit_module(self):  # открывает окно с редактированием модуля
        self.cm.show()

    def start_exam(self):
        self.ex.show()
        self.ex.new_round()

    def show_module(self):  # открывает окно с просмотром модуля
        self.sm.show()
        self.sm.show_table()

    def start_exercises(self):  # открывает окно для выбора упражнений
        self.se.show()


app = QtWidgets.QApplication(sys.argv)
mem = Memorize()
mem.show()
sys.exit(app.exec_())