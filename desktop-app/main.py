import sys
from PyQt5.QtWidgets import QApplication, QPushButton, QFileDialog, QMessageBox
import matplotlib.pyplot as plt
from api import upload_csv


def select_file():
    file_path, _ = QFileDialog.getOpenFileName(
        None,
        "Select CSV File",
        "",
        "CSV Files (*.csv)"
    )

    if not file_path:
        return

    data = upload_csv(file_path)

    # ✅ Safety check (MOST IMPORTANT)
    if data is None:
        QMessageBox.critical(
            None,
            "Upload Failed",
            "Backend error or invalid CSV file.\nCheck terminal output."
        )
        return

    # ✅ Chart show
    plt.figure(figsize=(6, 4))
    plt.bar(
        data["type_distribution"].keys(),
        data["type_distribution"].values()
    )
    plt.title("Equipment Type Distribution")
    plt.xlabel("Type")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.show()


app = QApplication(sys.argv)

btn = QPushButton("Upload CSV")
btn.setFixedSize(200, 50)
btn.clicked.connect(select_file)

btn.show()
sys.exit(app.exec_())
