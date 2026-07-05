# -*- coding: utf-8 -*-
"""
gui.py — გასაზიარებელი GUI ვიჯეტი (DownloaderWidget).

ამ ერთსა და იმავე ვიჯეტს იყენებს:
  * standalone.py — ცალკე გაშვებული პროგრამა
  * plugin.py     — QGIS ფლაგინის დიალოგი

PyQt5-ს ვიყენებთ პირდაპირ — QGIS-შიც PyQt5-ია, ამიტომ ორივეგან მუშაობს.
"""

import os

# ვცდილობთ ჯერ package-ის შიგნიდან (QGIS), მერე ცალკე გაშვებისას.
try:
    from .qt import (
        QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton,
        QProgressBar, QPlainTextEdit, QFileDialog, QSpinBox, QFormLayout,
    )
    from .core import DownloadWorker
except ImportError:
    from qt import (
        QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton,
        QProgressBar, QPlainTextEdit, QFileDialog, QSpinBox, QFormLayout,
    )
    from core import DownloadWorker


def _human(num_bytes):
    """ბაიტების ადამიანურ ფორმატში გადაყვანა."""
    size = float(num_bytes)
    for unit in ("B", "KB", "MB", "GB"):
        if size < 1024.0:
            return "{0:.1f} {1}".format(size, unit)
        size /= 1024.0
    return "{0:.1f} TB".format(size)


class DownloaderWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.worker = None
        self._build_ui()

    # ------------------------------------------------------------------ UI
    def _build_ui(self):
        root = QVBoxLayout(self)

        # --- პარამეტრები: საქაღალდე + QGIS ვერსია ---
        form = QFormLayout()

        folder_row = QHBoxLayout()
        self.path_edit = QLineEdit()
        self.path_edit.setPlaceholderText("აირჩიე საქაღალდე, სადაც ჩამოიწერება ფლაგინები…")
        browse_btn = QPushButton("დათვალიერება…")
        browse_btn.clicked.connect(self._browse)
        folder_row.addWidget(self.path_edit)
        folder_row.addWidget(browse_btn)
        form.addRow("საქაღალდე:", folder_row)

        self.ver_major = QSpinBox()
        self.ver_major.setRange(3, 3)
        self.ver_major.setValue(3)
        self.ver_minor = QSpinBox()
        self.ver_minor.setRange(0, 99)
        self.ver_minor.setValue(34)
        ver_row = QHBoxLayout()
        ver_row.addWidget(self.ver_major)
        ver_row.addWidget(QLabel("."))
        ver_row.addWidget(self.ver_minor)
        ver_row.addStretch(1)
        form.addRow("QGIS ვერსია:", ver_row)

        root.addLayout(form)

        # --- ღილაკები ---
        btn_row = QHBoxLayout()
        self.start_btn = QPushButton("დაწყება")
        self.pause_btn = QPushButton("პაუზა")
        self.stop_btn = QPushButton("გაჩერება")
        self.pause_btn.setEnabled(False)
        self.stop_btn.setEnabled(False)
        self.start_btn.clicked.connect(self._start)
        self.pause_btn.clicked.connect(self._toggle_pause)
        self.stop_btn.clicked.connect(self._stop)
        btn_row.addWidget(self.start_btn)
        btn_row.addWidget(self.pause_btn)
        btn_row.addWidget(self.stop_btn)
        btn_row.addStretch(1)
        root.addLayout(btn_row)

        # --- საერთო პროგრესი ---
        self.overall_label = QLabel("მზადაა.")
        root.addWidget(self.overall_label)
        self.overall_bar = QProgressBar()
        root.addWidget(self.overall_bar)

        # --- მიმდინარე ფაილის პროგრესი ---
        self.file_label = QLabel("")
        root.addWidget(self.file_label)
        self.file_bar = QProgressBar()
        root.addWidget(self.file_bar)

        # --- ლოგი ---
        self.log_view = QPlainTextEdit()
        self.log_view.setReadOnly(True)
        root.addWidget(self.log_view, 1)

    # -------------------------------------------------------------- helpers
    def _browse(self):
        path = QFileDialog.getExistingDirectory(self, "აირჩიე საქაღალდე")
        if path:
            self.path_edit.setText(path)

    def _log(self, text):
        self.log_view.appendPlainText(text)

    def _qgis_version(self):
        return "{0}.{1}".format(self.ver_major.value(), self.ver_minor.value())

    # ---------------------------------------------------------------- start
    def _start(self):
        dest = self.path_edit.text().strip()
        if not dest:
            self._log("⚠ ჯერ აირჩიე საქაღალდე.")
            return

        self.worker = DownloadWorker(dest, self._qgis_version(), self)
        self.worker.log.connect(self._log)
        self.worker.listReady.connect(self._on_list_ready)
        self.worker.overallProgress.connect(self._on_overall)
        self.worker.fileProgress.connect(self._on_file)
        self.worker.statusChanged.connect(self._on_status)
        self.worker.finishedAll.connect(self._on_finished)

        self.start_btn.setEnabled(False)
        self.pause_btn.setEnabled(True)
        self.pause_btn.setText("პაუზა")
        self.stop_btn.setEnabled(True)
        self.overall_bar.setValue(0)
        self.file_bar.setValue(0)
        self._log("--- დაწყება: {0} ---".format(dest))
        self.worker.start()

    def _toggle_pause(self):
        if not self.worker:
            return
        if self.worker.is_paused():
            self.worker.resume()
            self.pause_btn.setText("პაუზა")
        else:
            self.worker.pause()
            self.pause_btn.setText("გაგრძელება")

    def _stop(self):
        if self.worker:
            self._log("--- ჩერდება… ---")
            self.worker.stop()

    # --------------------------------------------------------- worker slots
    def _on_list_ready(self, total):
        self.overall_bar.setRange(0, max(total, 1))
        self.overall_label.setText("სულ {0} ფლაგინი.".format(total))

    def _on_overall(self, done, total):
        self.overall_bar.setValue(done)
        self.overall_label.setText("პროგრესი: {0} / {1}".format(done, total))

    def _on_file(self, name, done, total):
        if total > 0:
            self.file_bar.setRange(0, total)
            self.file_bar.setValue(done)
            self.file_label.setText(
                "{0} — {1} / {2}".format(name, _human(done), _human(total))
            )
        else:
            # უცნობი ზომა — განუსაზღვრელი ("marquee") რეჟიმი.
            self.file_bar.setRange(0, 0)
            self.file_label.setText("{0} — {1}".format(name, _human(done)))

    def _on_status(self, status):
        labels = {"running": "მიმდინარეობს…", "paused": "დაპაუზებულია",
                  "stopped": "გაჩერებულია"}
        if status in labels:
            self.file_label.setText(labels[status])

    def _on_finished(self, downloaded, skipped, failed):
        self.file_bar.setRange(0, 1)
        self.file_bar.setValue(0)
        self.file_label.setText("")
        self._log(
            "--- დასრულდა: ჩამოწერილი {0}, გამოტოვებული {1}, ჩავარდნილი {2} ---"
            .format(downloaded, skipped, failed)
        )
        self.start_btn.setEnabled(True)
        self.pause_btn.setEnabled(False)
        self.stop_btn.setEnabled(False)
        self.worker = None
