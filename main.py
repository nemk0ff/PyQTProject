import sys
import pymysql
from PyQt6.QtWidgets import *
from PyQt6.QtCore import Qt

# Подключение к БД
def db_connect():
    return pymysql.connect(
        host='localhost',
        user='root',
        password='',  # укажите ваш пароль
        database='flower_shop',
        charset='utf8mb4',
        cursorclass=pymysql.cursors.DictCursor
    )

class LoginWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        layout = QVBoxLayout()
        self.username = QLineEdit()
        self.password = QLineEdit()
        self.password.setEchoMode(QLineEdit.EchoMode.Password)
        layout.addWidget(QLabel('Логин:'))
        layout.addWidget(self.username)
        layout.addWidget(QLabel('Пароль:'))
        layout.addWidget(self.password)
        btn = QPushButton('Войти')
        btn.clicked.connect(self.check_login)
        layout.addWidget(btn)
        self.setLayout(layout)
        self.setWindowTitle('Авторизация')

    def check_login(self):
        conn = db_connect()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username=%s AND password=%s",
                      (self.username.text(), self.password.text()))
        user = cursor.fetchone()
        conn.close()

        if user:
            self.main_window = MainWindow(user)
            self.main_window.show()
            self.close()
        else:
            QMessageBox.warning(self, 'Ошибка', 'Неверный логин или пароль')

class MainWindow(QMainWindow):
    def __init__(self, user):
        super().__init__()
        self.user = user
        self.initUI()

    def initUI(self):
        self.setWindowTitle(f'Цветочный магазин - {self.user["role"]}')
        self.setGeometry(100, 100, 800, 500)

        # Центральный виджет
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)

        # Вкладки
        self.tabs = QTabWidget()
        layout.addWidget(self.tabs)

        # Таблица цветов
        self.flower_table = QTableWidget()
        self.tabs.addTab(self.flower_table, "Цветы")

        # Таблица клиентов
        self.client_table = QTableWidget()
        self.tabs.addTab(self.client_table, "Клиенты")

        # Кнопки
        btn_layout = QHBoxLayout()

        if self.user['role'] in ['admin', 'user']:
            self.load_flowers_btn = QPushButton('Загрузить цветы')
            self.load_flowers_btn.clicked.connect(self.load_flowers)
            btn_layout.addWidget(self.load_flowers_btn)

            self.load_clients_btn = QPushButton('Загрузить клиентов')
            self.load_clients_btn.clicked.connect(self.load_clients)
            btn_layout.addWidget(self.load_clients_btn)

            self.filter_btn = QPushButton('Фильтровать цветы')
            self.filter_btn.clicked.connect(self.show_filter_dialog)
            btn_layout.addWidget(self.filter_btn)

            self.add_client_btn = QPushButton('Добавить клиента')
            self.add_client_btn.clicked.connect(self.add_client)
            btn_layout.addWidget(self.add_client_btn)

        layout.addLayout(btn_layout)

        # Загружаем данные
        if self.user['role'] in ['admin', 'user']:
            self.load_flowers()

    def load_flowers(self, filter_sql=""):
        conn = db_connect()
        cursor = conn.cursor()
        cursor.execute(f"SELECT * FROM flowers {filter_sql}")
        data = cursor.fetchall()
        conn.close()

        self.flower_table.setRowCount(len(data))
        self.flower_table.setColumnCount(6)
        self.flower_table.setHorizontalHeaderLabels(['ID', 'Название', 'Цвет', 'Тип', 'Цена', 'Количество'])

        for i, row in enumerate(data):
            for j, key in enumerate(['id', 'name', 'color', 'type', 'price', 'quantity']):
                self.flower_table.setItem(i, j, QTableWidgetItem(str(row[key])))

    def load_clients(self):
        conn = db_connect()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM clients")
        data = cursor.fetchall()
        conn.close()

        self.client_table.setRowCount(len(data))
        self.client_table.setColumnCount(4)
        self.client_table.setHorizontalHeaderLabels(['ID', 'ФИО', 'Телефон', 'Email'])

        for i, row in enumerate(data):
            for j, key in enumerate(['id', 'full_name', 'phone', 'email']):
                self.client_table.setItem(i, j, QTableWidgetItem(str(row[key])))

    def show_filter_dialog(self):
        dialog = QDialog(self)
        dialog.setWindowTitle("Фильтр цветов")
        layout = QVBoxLayout(dialog)

        self.filter_name = QLineEdit()
        self.filter_color = QLineEdit()
        self.filter_type = QLineEdit()

        layout.addWidget(QLabel("Название:"))
        layout.addWidget(self.filter_name)
        layout.addWidget(QLabel("Цвет:"))
        layout.addWidget(self.filter_color)
        layout.addWidget(QLabel("Тип:"))
        layout.addWidget(self.filter_type)

        btn_box = QHBoxLayout()
        filter_btn = QPushButton("Применить фильтр")
        filter_btn.clicked.connect(lambda: self.apply_filter(dialog))
        btn_box.addWidget(filter_btn)

        clear_btn = QPushButton("Показать все")
        clear_btn.clicked.connect(lambda: self.clear_filter(dialog))
        btn_box.addWidget(clear_btn)

        layout.addLayout(btn_box)
        dialog.setLayout(layout)
        dialog.exec()

    def apply_filter(self, dialog):
        conditions = []
        if self.filter_name.text():
            conditions.append(f"name LIKE '%{self.filter_name.text()}%'")
        if self.filter_color.text():
            conditions.append(f"color LIKE '%{self.filter_color.text()}%'")
        if self.filter_type.text():
            conditions.append(f"type LIKE '%{self.filter_type.text()}%'")

        filter_sql = "WHERE " + " AND ".join(conditions) if conditions else ""
        self.load_flowers(filter_sql)
        dialog.close()

    def clear_filter(self, dialog):
        self.load_flowers()
        dialog.close()

    def add_client(self):
        dialog = QDialog(self)
        dialog.setWindowTitle("Добавить клиента")
        layout = QVBoxLayout(dialog)

        name = QLineEdit()
        phone = QLineEdit()
        email = QLineEdit()

        layout.addWidget(QLabel("ФИО:"))
        layout.addWidget(name)
        layout.addWidget(QLabel("Телефон:"))
        layout.addWidget(phone)
        layout.addWidget(QLabel("Email:"))
        layout.addWidget(email)

        btn = QPushButton("Сохранить")
        btn.clicked.connect(lambda: self.save_client(name.text(), phone.text(), email.text(), dialog))
        layout.addWidget(btn)

        dialog.setLayout(layout)
        dialog.exec()

    def save_client(self, name, phone, email, dialog):
        conn = db_connect()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO clients (full_name, phone, email) VALUES (%s, %s, %s)",
                      (name, phone, email))
        conn.commit()
        conn.close()
        QMessageBox.information(self, "Успех", "Клиент добавлен")
        self.load_clients()
        dialog.close()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    login = LoginWindow()
    login.show()
    sys.exit(app.exec())