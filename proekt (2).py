import io
import sys
from PyQt6 import uic
from PyQt6.QtWidgets import QMainWindow, QApplication, QPushButton, QLabel, QCheckBox
import sqlite3
import datetime as dt
import locale
from PyQt6.QtGui import QPixmap
from random import choice

template = '''<?xml version="1.0" encoding="UTF-8"?>
<ui version="4.0">
 <class>MainWindow</class>
 <widget class="QWidget" name="MainWindow">
  <property name="geometry">
   <rect>
    <x>0</x>
    <y>0</y>
    <width>686</width>
    <height>609</height>
   </rect>
  </property>
  <property name="windowTitle">
   <string>MainWindow</string>
  </property>
  <widget class="QWidget" name="centralwidget">
   <widget class="QPushButton" name="pushButton">
    <property name="geometry">
     <rect>
      <x>460</x>
      <y>40</y>
      <width>171</width>
      <height>41</height>
     </rect>
    </property>
    <property name="text">
     <string>Добавить список дел</string>
    </property>
   </widget>
   <widget class="QPushButton" name="pushButton_2">
    <property name="geometry">
     <rect>
      <x>430</x>
      <y>490</y>
      <width>201</width>
      <height>51</height>
     </rect>
    </property>
    <property name="text">
     <string>Текущая неделя</string>
    </property>
   </widget>
   <widget class="QDateEdit" name="dateEdit">
    <property name="geometry">
     <rect>
      <x>60</x>
      <y>70</y>
      <width>221</width>
      <height>41</height>
     </rect>
    </property>
   </widget>
   <widget class="QPlainTextEdit" name="plainTextEdit">
    <property name="geometry">
     <rect>
      <x>60</x>
      <y>180</y>
      <width>571</width>
      <height>281</height>
     </rect>
    </property>
   </widget>
   <widget class="QLabel" name="label">
    <property name="geometry">
     <rect>
      <x>60</x>
      <y>30</y>
      <width>151</width>
      <height>31</height>
     </rect>
    </property>
    <property name="text">
     <string>Выберите дату</string>
    </property>
   </widget>
   <widget class="QLabel" name="label_2">
    <property name="geometry">
     <rect>
      <x>60</x>
      <y>130</y>
      <width>321</width>
      <height>41</height>
     </rect>
    </property>
    <property name="lineWidth">
     <number>1</number>
    </property>
    <property name="text">
     <string>Введите запланированные дела (каждое с новой строки)</string>
    </property>
   </widget>
  </widget>
  <widget class="QMenuBar" name="menubar">
   <property name="geometry">
    <rect>
     <x>0</x>
     <y>0</y>
     <width>686</width>
     <height>21</height>
    </rect>
   </property>
  </widget>
  <widget class="QStatusBar" name="statusbar"/>
 </widget>
 <resources/>
 <connections/>
</ui>
'''
reg = '''<?xml version="1.0" encoding="UTF-8"?>
<ui version="4.0">
 <class>MainWindow</class>
 <widget class="QMainWindow" name="MainWindow">
  <property name="geometry">
   <rect>
    <x>0</x>
    <y>0</y>
    <width>564</width>
    <height>446</height>
   </rect>
  </property>
  <property name="windowTitle">
   <string>MainWindow</string>
  </property>
  <widget class="QWidget" name="centralwidget">
   <widget class="QLabel" name="label">
    <property name="geometry">
     <rect>
      <x>80</x>
      <y>40</y>
      <width>161</width>
      <height>31</height>
     </rect>
    </property>
    <property name="text">
     <string>Пройдите авторизацию</string>
    </property>
   </widget>
   <widget class="QLineEdit" name="lineEdit">
    <property name="geometry">
     <rect>
      <x>80</x>
      <y>150</y>
      <width>231</width>
      <height>31</height>
     </rect>
    </property>
   </widget>
   <widget class="QLineEdit" name="lineEdit_2">
    <property name="geometry">
     <rect>
      <x>80</x>
      <y>270</y>
      <width>241</width>
      <height>31</height>
     </rect>
    </property>
   </widget>
   <widget class="QLabel" name="label_2">
    <property name="geometry">
     <rect>
      <x>80</x>
      <y>110</y>
      <width>91</width>
      <height>16</height>
     </rect>
    </property>
    <property name="text">
     <string>Введите логин</string>
    </property>
   </widget>
   <widget class="QLabel" name="label_3">
    <property name="geometry">
     <rect>
      <x>80</x>
      <y>230</y>
      <width>111</width>
      <height>21</height>
     </rect>
    </property>
    <property name="text">
     <string>Введите пароль</string>
    </property>
   </widget>
   <widget class="QPushButton" name="pushButton">
    <property name="geometry">
     <rect>
      <x>80</x>
      <y>340</y>
      <width>151</width>
      <height>31</height>
     </rect>
    </property>
    <property name="text">
     <string>Далее =&gt;</string>
    </property>
   </widget>
  </widget>
  <widget class="QMenuBar" name="menubar">
   <property name="geometry">
    <rect>
     <x>0</x>
     <y>0</y>
     <width>564</width>
     <height>21</height>
    </rect>
   </property>
  </widget>
  <widget class="QStatusBar" name="statusbar"/>
 </widget>
 <resources/>
 <connections/>
</ui>'''


class registration(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi(io.StringIO(reg), self)
        self.pushButton.clicked.connect(self.open)

    def open(self):
        self.log = self.lineEdit.text()
        self.pas = self.lineEdit_2.text()
        conn = sqlite3.connect('listt_event.db')
        cur = conn.cursor()
        res1 = f"SELECT password FROM users WHERE login = '{self.log}'"
        self.us_id = cur.execute(f"SELECT id FROM users WHERE login = '{self.log}'").fetchone()
        res = cur.execute(res1).fetchone()
        if res:
            if res[0] != self.pas:
                self.pushButton.setText('Данные не найдены. Попробуйте ещё раз.')
            else:
                self.second = schedule(self.us_id[0], self.log, self.pas)
                self.second.show()
                self.hide()
        else:
            cur.execute(f'INSERT INTO users(login, password) VALUES("{self.log}", "{self.pas}")')
            conn.commit()
        conn.close()


class schedule(QMainWindow):
    def __init__(self, *args):
        self.login = args[-2]
        self.password = args[-1]
        self.us_id = args[-3]
        super().__init__()
        uic.loadUi(io.StringIO(template), self)
        self.pushButton_2.clicked.connect(self.open)
        self.pushButton.clicked.connect(self.save)

    def save(self):
        self.data = str(self.dateEdit.date().toPyDate())
        self.dela = self.plainTextEdit.toPlainText().split('\n')
        conn = sqlite3.connect('listt_event.db')
        cur = conn.cursor()
        for i in self.dela:
            cur.execute(f'INSERT INTO event(user_id, event, date) VALUES("{self.us_id}", "{i}", "{self.data}")')
            conn.commit()
        conn.close()


    def open(self):
        self.second = week(self.us_id, self.login, self.password)
        self.second.show()
        self.hide()


class week(QMainWindow):
    def __init__(self, *args):
        self.arg = args
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setGeometry(300, 300, 936, 494)
        btn0 = QPushButton('Понедельник', self)
        btn0.resize(131, 121)
        btn0.move(70, 100)
        btn1 = QPushButton('Вторник', self)
        btn1.resize(131, 121)
        btn1.move(280, 100)
        btn2 = QPushButton('Среда', self)
        btn2.resize(131, 121)
        btn2.move(490, 100)
        btn3 = QPushButton('Четверг', self)
        btn3.resize(131, 121)
        btn3.move(700, 100)
        btn4 = QPushButton('Пятница', self)
        btn4.resize(131, 121)
        btn4.move(70, 270)
        btn5 = QPushButton('Суббота', self)
        btn5.resize(131, 121)
        btn5.move(280, 270)
        btn6 = QPushButton('Воскресенье', self)
        btn6.resize(131, 121)
        btn6.move(490, 270)
        btn7 = QPushButton('Не выполненные дела', self)
        btn7.resize(131, 121)
        btn7.move(700, 270)
        btn_back = QPushButton('Вернутся обратно', self)
        btn_back.resize(131, 40)
        btn_back.move(70, 40)
        btn_back.clicked.connect(self.close)
        btn0.clicked.connect(lambda: self.day(0))
        btn1.clicked.connect(lambda: self.day(1))
        btn2.clicked.connect(lambda: self.day(2))
        btn3.clicked.connect(lambda: self.day(3))
        btn4.clicked.connect(lambda: self.day(4))
        btn5.clicked.connect(lambda: self.day(5))
        btn6.clicked.connect(lambda: self.day(6))
        btn7.clicked.connect(self.fn)

    def fn(self):
        sp = []
        data_now = dt.date.today()
        while data_now.weekday() != 0:
            sp.append(data_now)
            data_now -= dt.timedelta(days=1)
        sp.append(data_now)
        self.second = day_week(sp, *self.arg)
        self.second.show()
        self.hide()


    def close(self):
        self.sec = schedule(*self.arg)
        self.sec.show()
        self.hide()

    def day(self, dn):
        data_now = dt.date.today().weekday()
        dat = dt.date.today()
        key = ''
        if data_now > dn:
            inter = data_now - dn
            key = dat - dt.timedelta(days=inter)
        elif data_now < dn:
            inter = dn - data_now
            key = dat + dt.timedelta(days=inter)
        elif data_now == dn:
            key = dat
        self.second = day_week(key, *self.arg)
        self.second.show()
        self.hide()


class day_week(QMainWindow):
    def __init__(self, a, *args):
        self.a = a
        self.arg = args

        super().__init__()
        self.initUI()

    def initUI(self):
        self.setGeometry(300, 300, 700, 700)
        self.label = QLabel(self)
        self.label.resize(150, 20)
        self.label.move(70, 40)
        self.btnn = QPushButton('Подтвердить', self)
        self.btnn.resize(150, 20)
        self.btnn.move(400, 40)
        self.btnn.clicked.connect(self.fn)
        btn_back = QPushButton('Вернутся обратно', self)
        btn_back.resize(150, 20)
        btn_back.move(400, 80)
        btn_back.clicked.connect(self.close)

        if type(self.a) != list:
            locale.setlocale(locale.LC_ALL, 'ru_RU') #день
            self.label.setText(f"{self.a.strftime('%A')}     {self.a.strftime("%d.%m.%Y")}") #день
            conn = sqlite3.connect('listt_event.db')
            cur = conn.cursor()
            www = self.a.strftime('%Y-%m-%d')
            dela = cur.execute(f'SELECT event FROM event WHERE date = "{www}"').fetchall()
            conn.close()
        else:
            self.label.setText('Не выполненные задания:')
            dela = []
            conn = sqlite3.connect('listt_event.db')
            cur = conn.cursor()
            for i in self.a:
                www = i.strftime('%Y-%m-%d')
                d = cur.execute(f'SELECT event FROM event WHERE date = "{www}"').fetchall()
                for j in d:
                    dela.append(j)
        k = 70
        if len(dela) > 0:
            self.sl = {}
            self.pixmap = QPixmap("xxx.jpg")
            self.image = QLabel(self)
            self.image.move(350, 150)
            self.image.resize(250, 250)
            self.image.setPixmap(self.pixmap)
            for i in dela:
                self.label = QLabel(self)
                self.label.resize(500, 20)
                self.label.move(70, k)
                self.label.setText(i[0])
                self.checkbox = QCheckBox(self)
                self.checkbox.move(50, k)
                self.sl[self.checkbox] = self.label.text()
                k += 30
        else:
            a = choice(['www.jpg', 'uuu.jpg', 'sss.jpg'])
            self.label.setText('Жизнь одна, кайфуйте!')
            self.pixmap = QPixmap(a)
            self.image = QLabel(self)
            self.image.move(100, 100)
            self.image.resize(500, 550)
            self.image.setPixmap(self.pixmap)

    def fn(self):
        conn = sqlite3.connect('listt_event.db')
        for i in self.sl:
            if i.isChecked():
                cur = conn.cursor()
                cur.execute(f'DELETE from event WHERE event = "{self.sl[i]}"')
            conn.commit()
        conn.close()

    def close(self):
        self.sec = week(*self.arg)
        self.sec.show()
        self.hide()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = registration()
    ex.show()
    sys.exit(app.exec())