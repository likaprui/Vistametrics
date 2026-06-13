import sys
import os
# იძულებით ვამატებთ მთავარ გზას, რომ 'database' მოდული ყოველთვის იპოვოს
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QTextEdit, QLabel
from PyQt5.QtWebEngineWidgets import QWebEngineView
from PyQt5.QtCore import QUrl, Qt
from PyQt5.QtGui import QFont

from database.connection import init_db, get_db
from database.models import Product

class VistaMetricsApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("VistaMetrics Flow - AI Operational System")
        self.setGeometry(50, 50, 1280, 850)
        
        init_db() #ბაზის ინიციალიზაცია
        
        self.central_widget=QWidget()
        self.setCentralWidget(self.central_widget)
        self.main_layout=QVBoxLayout(self.central_widget)
        self.main_layout.setContentsMargins(5, 5, 5, 5)
        self.setStyleSheet("background-color: #0b0f19; color: #ffffff;")

        self.init_ui()

    def init_ui(self):
        # ---- ზედა ზონა: React დეშბორდის ჩაშენება (QWebEngineView) ----
        self.web_view= QWebEngineView()

        
        self.web_view.setUrl(QUrl("http://localhost:3000")) 
        self.main_layout.addWidget(self.web_view, stretch=4)

        # ---- ქვედა ზონა: Hacker-Style საოპერაციო ლოგები ----
        log_title=QLabel("SYSTEM OPERATIONAL LOGS (REAL-TIME AGENT FLOWS)")
        log_title.setFont(QFont("Consolas", 9, QFont.Bold))
        log_title.setStyleSheet("color: #10b981; padding-left: 5px; margin-top: 5px;")
        self.main_layout.addWidget(log_title)

        self.log_console=QTextEdit()
        self.log_console.setReadOnly(True)
        self.log_console.setFont(QFont("Consolas", 10))
        self.log_console.setStyleSheet("""
            background-color: #05070c; 
            color: #38bdf8; 
            border: 1px solid #10b981; 
            border-radius: 6px;
        """)
        self.main_layout.addWidget(self.log_console, stretch=1)

        # საწყისი ლოგების ბეჭდვა
        self.log_message("SYSTEM", "VistaMetrics Flow Multi-Agent Engine: ACTIVE.")
        self.log_message("UI_RENDER", "React Frontend detected. Injecting layout into QWebEngineView...")
        
        db=get_db()
        prod_count= db.query(Product).count()
        self.log_message("DB_STATUS", f"Successfully synced with SQLite. Total inventory items: {prod_count}")
        db.close()

    def log_message(self, tag, message):
        self.log_console.append(f"[SYS] [{tag}] > {message}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = VistaMetricsApp()
    window.show()
    sys.exit(app.exec_())