import sys
from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout

class StateManager(QWidget):
    def __init__(self):
        super().__init__()
        self.is_on = False
        self.setWindowTitle("Состояние")
        self.setFixedSize(300, 200)

        self.label = QLabel("Состояние: выключено")
        self.button = QPushButton("Включить")
        self.button.clicked.connect(self.toggle_state)

        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addWidget(self.button)
        self.setLayout(layout)

    def toggle_state(self):
        self.is_on = not self.is_on
        if self.is_on:
            self.label.setText("Состояние: включено")
            self.button.setText("Выключить")
        else:
            self.label.setText("Состояние: выключено")
            self.button.setText("Включить")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = StateManager()
    window.show()
    sys.exit(app.exec())