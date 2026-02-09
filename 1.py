# ------------------UYGA VAZIFA ---------------
# --------------MASALA.1----------
# from PyQt5.QtWidgets import (
#     QApplication,QWidget,QPushButton,QVBoxLayout
# )

# class Window(QWidget):
#     def __init__(self):
#         super().__init__()

#         self.setWindowTitle("No 1")
#         self.setGeometry(200,200,300,200)

#         layout = QVBoxLayout()

#         self.bt1 = QPushButton("Button 1 ")
#         self.bt2 = QPushButton("Button 2 ")
#         self.bt3 = QPushButton("Button 3")

#         self.bt1.clicked.connect(self.button_clicked)
#         self.bt2.clicked.connect(self.button_clicked)
#         self.bt3.clicked.connect(self.button_clicked)

#         layout.addWidget(self.bt1)
#         layout.addWidget(self.bt2)
#         layout.addWidget(self.bt3)

#         self.setLayout(layout)

#     def button_clicked(self):
#         btn = self.sender()
#         print(f"{btn.text()} bosildi .")

# app = QApplication([])          
# window = Window()
# window.show()
# app.exec_()  

# --------------MASALA.2----------

# from PyQt5.QtWidgets import (
#     QApplication,QWidget,QPushButton,QVBoxLayout,QLabel
# )

# class Window(QWidget):
#     def __init__(self):
#         super().__init__()

#         self.setWindowTitle("No 2")
#         self.setGeometry(200,200,300,200)

#         self.label = QLabel("Bosing")
       
#         self.bt_left = QPushButton("Chapga")
#         self.bt_center = QPushButton("O'rtaga")
#         self.bt_right = QPushButton("O'ngga")

#         self.bt_left.clicked.connect(self.button_clicked)
#         self.bt_center.clicked.connect(self.button_clicked)
#         self.bt_right.clicked.connect(self.button_clicked)

#         hbox = QVBoxLayout()
#         hbox.addWidget(self.bt_left)
#         hbox.addWidget(self.bt_center)
#         hbox.addWidget(self.bt_right)

#         vbox = QVBoxLayout()
#         vbox.addStretch()
#         vbox.addWidget(self.label, 0)
#         vbox.addStretch()
#         vbox.addLayout(hbox)

#         self.setLayout(vbox)

#     def button_clicked(self):
#         btn = self.sender()
#         self.label.setText(btn.text())


# app = QApplication([])
# window = Window()
# window.show()
# app.exec_()        


# --------------MASALA.3----------
# import sys
# from PyQt5.QtWidgets import (
#     QApplication, QWidget, QLabel,
#     QComboBox, QVBoxLayout
# )

# class Window(QWidget):
#     def __init__(self):
#         super().__init__()

#         self.setWindowTitle("No 3")
#         self.setGeometry(200, 200, 300, 150)

#         self.label = QLabel("Tilni tanlang")

#         self.combo = QComboBox()
#         self.combo.addItem("Python")
#         self.combo.addItem("C++")
#         self.combo.addItem("Java")

#         self.combo.currentTextChanged.connect(self.combo_changed)

#         layout = QVBoxLayout()
#         layout.addWidget(self.combo)
#         layout.addWidget(self.label)

#         self.setLayout(layout)

#     def combo_changed(self, text):
#         self.label.setText(text)

# app = QApplication(sys.argv)
# window = Window()
# window.show()
# sys.exit(app.exec_())


# --------------MASALA.4----------

# from PyQt5.QtWidgets import (
#     QApplication, QWidget, QLineEdit,
#     QPushButton, QComboBox,
#     QHBoxLayout, QVBoxLayout
# )

# class Window(QWidget):
#     def __init__(self):
#         super().__init__()

#         self.setWindowTitle("No 4")

#         self.line = QLineEdit()
#         self.btn = QPushButton("Qo'shish")
#         self.combo = QComboBox()

#         self.btn.clicked.connect(self.add_item)

#         hbox = QHBoxLayout()
#         hbox.addWidget(self.line)
#         hbox.addWidget(self.btn)

#         vbox = QVBoxLayout()
#         vbox.addLayout(hbox)
#         vbox.addWidget(self.combo)

#         self.setLayout(vbox)

#     def add_item(self):
#         text = self.line.text().strip()
#         if text:
#             self.combo.addItem(text)
#             self.line.clear()

# app = QApplication([]) 
# window = Window()
# window.show()
# app.exec_()

# --------------MASALA.5----------

# from PyQt5.QtWidgets import (
#     QApplication, QWidget, QCheckBox,
#     QLabel, QVBoxLayout
# )

# class Window(QWidget):
#     def __init__(self):
#         super().__init__()

#         self.setWindowTitle("No 5")
#         self.setGeometry(200, 200, 300, 200)

#         # Checkboxlar
#         self.cb_olma = QCheckBox("Olma : 5000 so'm")
#         self.cb_banan = QCheckBox("Banan : 7000 so'm")
#         self.cb_uzum = QCheckBox("Uzum : 8000 so'm")

        
#         self.prices = {
#             self.cb_olma: 5000,
#             self.cb_banan: 7000,
#             self.cb_uzum: 8000
#         }

        
#         self.label = QLabel("Umumiy narx: 0 so'm")

#         self.cb_olma.stateChanged.connect(self.calculate_total)
#         self.cb_banan.stateChanged.connect(self.calculate_total)
#         self.cb_uzum.stateChanged.connect(self.calculate_total)

        
#         layout = QVBoxLayout()
#         layout.addWidget(self.cb_olma)
#         layout.addWidget(self.cb_banan)
#         layout.addWidget(self.cb_uzum)
#         layout.addWidget(self.label)

#         self.setLayout(layout)

#     def calculate_total(self):
#         total = 0
#         for checkbox, price in self.prices.items():
#             if checkbox.isChecked():
#                 total += price

#         self.label.setText(f"Umumiy narx: {total} so'm")

# app = QApplication([])
# window = Window()
# window.show()
# app.exec_()

# --------------MASALA.6----------

# from PyQt5.QtWidgets import (
#     QApplication, QWidget, QRadioButton, QVBoxLayout
# )

# class Window(QWidget):
#     def __init__(self):
#         super().__init__()

#         self.setWindowTitle("No 6")
#         self.setGeometry(200, 200, 300, 200)

        
#         self.rb_red = QRadioButton("Qizil")
#         self.rb_green = QRadioButton("Yashil")
#         self.rb_blue = QRadioButton("Ko'k")

        
#         self.rb_red.toggled.connect(self.change_color)
#         self.rb_green.toggled.connect(self.change_color)
#         self.rb_blue.toggled.connect(self.change_color)

        
#         layout = QVBoxLayout()
#         layout.addWidget(self.rb_red)
#         layout.addWidget(self.rb_green)
#         layout.addWidget(self.rb_blue)

#         self.setLayout(layout)

#     def change_color(self):
#         if self.rb_red.isChecked():
#             self.setStyleSheet("background-color: red;")
#         elif self.rb_green.isChecked():
#             self.setStyleSheet("background-color: green;")
#         elif self.rb_blue.isChecked():
#             self.setStyleSheet("background-color: blue;")

# app = QApplication([])
# window = Window()
# window.show()
# app.exec_()
