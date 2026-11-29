# -*- coding: utf-8 -*-

from PySide6 import QtCore, QtGui, QtWidgets


THEMES = {
    "light": {
        "bg": "#F5F5F7",
        "surface": "#FFFFFF",
        "surface_alt": "#F9F9FB",
        "surface_hover": "#FDF0F1",
        "surface_pressed": "#FADADD",
        "border": "#E5E5EA",
        "border_hover": "#E51923",
        "text": "#141414",
        "text_muted": "#66666E",
        "accent": "#E51923",
        "accent_hover": "#C8141D",
        "accent_pressed": "#A60F17",
        "accent_text": "#FFFFFF",
        "success_bg": "#1F1F24",
        "success_text": "#FFFFFF",
        "badge_bg": "#E51923",
        "badge_text": "#FFFFFF",
        "toggle_bg": "#F0F0F4",
        "toggle_hover": "#E5E5EC",
    },
    "dark": {
        "bg": "#121214",
        "surface": "#1C1C20",
        "surface_alt": "#222227",
        "surface_hover": "#2A181B",
        "surface_pressed": "#3A1C21",
        "border": "#2C2C32",
        "border_hover": "#EA2332",
        "text": "#F5F5F7",
        "text_muted": "#9E9EA8",
        "accent": "#EA2332",
        "accent_hover": "#CF1B28",
        "accent_pressed": "#B01420",
        "accent_text": "#FFFFFF",
        "success_bg": "#2E2E35",
        "success_text": "#FFFFFF",
        "badge_bg": "#EA2332",
        "badge_text": "#FFFFFF",
        "toggle_bg": "#26262C",
        "toggle_hover": "#313138",
    },
}


def build_stylesheet(theme_name: str) -> str:
    p = THEMES.get(theme_name, THEMES["light"])
    return f"""
    QMainWindow, QWidget#centralwidget {{
        background-color: {p["bg"]};
        color: {p["text"]};
        font-family: "Segoe UI", sans-serif;
    }}

    QFrame#sidebarFrame {{
        background-color: {p["surface"]};
        border: none;
        border-right: 1px solid {p["border"]};
    }}

    QLabel#navSectionLabel {{
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 0.8px;
        color: {p["text_muted"]};
        padding: 4px 6px;
    }}

    QPushButton[navButton="true"] {{
        background-color: transparent;
        color: {p["text"]};
        border: 1px solid transparent;
        border-radius: 10px;
        padding: 11px 12px;
        font-size: 13px;
        font-weight: 600;
        text-align: left;
    }}
    QPushButton[navButton="true"]:hover {{
        background-color: {p["surface_hover"]};
        border-color: {p["border"]};
    }}
    QPushButton[navButton="true"][active="true"] {{
        background-color: {p["surface_hover"]};
        border: 1px solid {p["accent"]};
        color: {p["text"]};
    }}

    QFrame#headerCard, QFrame#copyCard, QFrame#toolsCard {{
        background-color: {p["surface"]};
        border: 1px solid {p["border"]};
        border-radius: 14px;
    }}

    QLabel {{
        background-color: transparent;
        color: {p["text"]};
    }}

    QLabel#titleLabel {{
        font-size: 22px;
        font-weight: 700;
        letter-spacing: 0.4px;
        color: {p["text"]};
    }}

    QLabel#brandBadge {{
        background-color: {p["badge_bg"]};
        color: {p["badge_text"]};
        border-radius: 8px;
        padding: 4px 9px;
        font-size: 13px;
        font-weight: 700;
    }}

    QPushButton#safeModeBtn {{
        background-color: {p["surface_alt"]};
        color: {p["text"]};
        border: 1px solid {p["border"]};
        border-radius: 8px;
        padding: 4px 12px;
        font-size: 12px;
        font-weight: 600;
    }}
    QPushButton#safeModeBtn:hover {{
        background-color: {p["surface_hover"]};
        border-color: {p["border_hover"]};
    }}
    QPushButton#safeModeBtn:pressed {{
        background-color: {p["surface_pressed"]};
        border-color: {p["accent_pressed"]};
    }}

    QLabel#subtitleLabel {{
        font-size: 13px;
        font-weight: 400;
        color: {p["text_muted"]};
    }}

    QLabel#sectionLabel {{
        font-size: 14px;
        font-weight: 600;
        color: {p["text"]};
    }}

    QLabel#copyTitleLabel {{
        font-size: 15px;
        font-weight: 600;
        color: {p["text"]};
    }}

    QLabel#label_2 {{
        font-size: 12px;
        font-weight: 400;
        color: {p["text_muted"]};
        line-height: 1.35;
    }}

    QPushButton#themeToggleBtn {{
        background-color: {p["toggle_bg"]};
        color: {p["text"]};
        border: 1px solid {p["border"]};
        border-radius: 10px;
        padding: 8px 14px;
        font-size: 13px;
        font-weight: 600;
    }}
    QPushButton#themeToggleBtn:hover {{
        background-color: {p["toggle_hover"]};
        border-color: {p["border_hover"]};
    }}
    QPushButton#themeToggleBtn:pressed {{
        background-color: {p["surface_pressed"]};
    }}

    QPushButton#TextCopy {{
        background-color: {p["accent"]};
        color: {p["accent_text"]};
        border: none;
        border-radius: 10px;
        padding: 12px 20px;
        font-size: 13px;
        font-weight: 700;
    }}
    QPushButton#TextCopy:hover {{
        background-color: {p["accent_hover"]};
    }}
    QPushButton#TextCopy:pressed {{
        background-color: {p["accent_pressed"]};
    }}
    QPushButton#TextCopy[copied="true"] {{
        background-color: {p["success_bg"]};
        color: {p["success_text"]};
    }}

    QPushButton[toolButton="true"] {{
        background-color: {p["surface_alt"]};
        color: {p["text"]};
        border: 1px solid {p["border"]};
        border-radius: 10px;
        padding: 12px 14px;
        font-size: 13px;
        font-weight: 600;
        text-align: left;
    }}
    QPushButton[toolButton="true"]:hover {{
        background-color: {p["surface_hover"]};
        border: 1px solid {p["border_hover"]};
        color: {p["text"]};
    }}
    QPushButton[toolButton="true"]:pressed {{
        background-color: {p["surface_pressed"]};
        border: 1px solid {p["accent_pressed"]};
    }}

    QStatusBar {{
        background-color: {p["bg"]};
        color: {p["text_muted"]};
        border-top: 1px solid {p["border"]};
        font-size: 12px;
        padding: 2px 12px;
    }}

    QToolTip {{
        background-color: {p["surface"]};
        color: {p["text"]};
        border: 1px solid {p["border"]};
        border-radius: 6px;
        padding: 5px 8px;
        font-size: 12px;
    }}

    QMessageBox {{
        background-color: {p["surface"]};
        color: {p["text"]};
    }}
    QMessageBox QLabel {{
        color: {p["text"]};
        font-size: 13px;
    }}
    QMessageBox QPushButton {{
        background-color: {p["accent"]};
        color: {p["accent_text"]};
        border: none;
        border-radius: 8px;
        padding: 6px 18px;
        font-size: 13px;
        font-weight: 600;
        min-width: 80px;
    }}
    QMessageBox QPushButton:hover {{
        background-color: {p["accent_hover"]};
    }}
    """


def _new_canvas(size: int = 20) -> tuple[QtGui.QPixmap, QtGui.QPainter]:
    pixmap = QtGui.QPixmap(size, size)
    pixmap.fill(QtCore.Qt.GlobalColor.transparent)
    painter = QtGui.QPainter(pixmap)
    painter.setRenderHint(QtGui.QPainter.RenderHint.Antialiasing, True)
    return pixmap, painter


def _make_pen(color: str, width: float = 1.8) -> QtGui.QPen:
    pen = QtGui.QPen(QtGui.QColor(color), width)
    pen.setCapStyle(QtCore.Qt.PenCapStyle.RoundCap)
    pen.setJoinStyle(QtCore.Qt.PenJoinStyle.RoundJoin)
    return pen


def create_theme_icon(theme_name: str, color: str) -> QtGui.QIcon:
    pixmap, painter = _new_canvas(18)
    painter.setPen(_make_pen(color, 1.7))
    if theme_name == "dark":
        painter.drawEllipse(QtCore.QRectF(5.5, 5.5, 7.0, 7.0))
        rays = [
            (9, 1.8, 9, 3.3),
            (9, 14.7, 9, 16.2),
            (1.8, 9, 3.3, 9),
            (14.7, 9, 16.2, 9),
            (3.9, 3.9, 5.0, 5.0),
            (13.0, 13.0, 14.1, 14.1),
            (14.1, 3.9, 13.0, 5.0),
            (5.0, 13.0, 3.9, 14.1),
        ]
        for x1, y1, x2, y2 in rays:
            painter.drawLine(QtCore.QPointF(x1, y1), QtCore.QPointF(x2, y2))
    else:
        path = QtGui.QPainterPath()
        path.moveTo(13.5, 11.8)
        path.arcTo(QtCore.QRectF(3.0, 3.0, 12.0, 12.0), -30, -240)
        path.arcTo(QtCore.QRectF(6.8, 2.2, 9.2, 9.2), 140, 145)
        painter.drawPath(path)
    painter.end()
    return QtGui.QIcon(pixmap)


def create_copy_icon(color: str, copied: bool = False) -> QtGui.QIcon:
    pixmap, painter = _new_canvas(18)
    painter.setPen(_make_pen(color, 1.8))
    if copied:
        painter.drawLine(QtCore.QPointF(4.0, 9.5), QtCore.QPointF(7.5, 13.0))
        painter.drawLine(QtCore.QPointF(7.5, 13.0), QtCore.QPointF(14.2, 5.5))
    else:
        painter.drawRoundedRect(QtCore.QRectF(6.2, 6.2, 8.6, 9.2), 1.8, 1.8)
        painter.drawLine(QtCore.QPointF(4.0, 12.0), QtCore.QPointF(3.4, 12.0))
        painter.drawLine(QtCore.QPointF(3.4, 12.0), QtCore.QPointF(3.4, 3.4))
        painter.drawLine(QtCore.QPointF(3.4, 3.4), QtCore.QPointF(11.6, 3.4))
        painter.drawLine(QtCore.QPointF(11.6, 3.4), QtCore.QPointF(11.6, 4.2))
    painter.end()
    return QtGui.QIcon(pixmap)


def create_tool_icon(kind: str, color: str) -> QtGui.QIcon:
    pixmap, painter = _new_canvas(20)
    painter.setPen(_make_pen(color, 1.7))

    if kind == "trash":
        painter.drawLine(QtCore.QPointF(4.0, 5.5), QtCore.QPointF(16.0, 5.5))
        painter.drawLine(QtCore.QPointF(7.8, 3.5), QtCore.QPointF(12.2, 3.5))
        painter.drawRoundedRect(QtCore.QRectF(5.5, 5.5, 9.0, 11.0), 1.5, 1.5)
        painter.drawLine(QtCore.QPointF(8.3, 8.5), QtCore.QPointF(8.3, 13.5))
        painter.drawLine(QtCore.QPointF(11.7, 8.5), QtCore.QPointF(11.7, 13.5))
    elif kind == "shield":
        path = QtGui.QPainterPath()
        path.moveTo(10.0, 2.8)
        path.lineTo(16.0, 5.2)
        path.lineTo(15.2, 11.5)
        path.quadTo(14.0, 15.2, 10.0, 17.2)
        path.quadTo(6.0, 15.2, 4.8, 11.5)
        path.lineTo(4.0, 5.2)
        path.closeSubpath()
        painter.drawPath(path)
    elif kind == "bolt":
        path = QtGui.QPainterPath()
        path.moveTo(11.2, 2.8)
        path.lineTo(5.2, 10.8)
        path.lineTo(9.6, 10.8)
        path.lineTo(8.6, 17.2)
        path.lineTo(14.8, 9.2)
        path.lineTo(10.4, 9.2)
        path.closeSubpath()
        painter.drawPath(path)
    elif kind == "pulse":
        painter.drawRoundedRect(QtCore.QRectF(3.0, 4.0, 14.0, 12.0), 2.0, 2.0)
        painter.drawLine(QtCore.QPointF(5.0, 10.2), QtCore.QPointF(7.5, 10.2))
        painter.drawLine(QtCore.QPointF(7.5, 10.2), QtCore.QPointF(9.0, 6.8))
        painter.drawLine(QtCore.QPointF(9.0, 6.8), QtCore.QPointF(11.2, 13.4))
        painter.drawLine(QtCore.QPointF(11.2, 13.4), QtCore.QPointF(12.6, 10.2))
        painter.drawLine(QtCore.QPointF(12.6, 10.2), QtCore.QPointF(15.0, 10.2))
    elif kind == "unlock":
        painter.drawRoundedRect(QtCore.QRectF(4.8, 8.8, 10.4, 8.2), 2.0, 2.0)
        painter.drawArc(QtCore.QRectF(6.5, 3.2, 7.0, 8.0), 20 * 16, 160 * 16)
    elif kind == "search":
        painter.drawEllipse(QtCore.QRectF(3.5, 3.5, 9.5, 9.5))
        painter.drawLine(QtCore.QPointF(11.8, 11.8), QtCore.QPointF(16.3, 16.3))
    elif kind == "list":
        for y in (5.5, 10.0, 14.5):
            painter.drawLine(QtCore.QPointF(4.0, y), QtCore.QPointF(4.8, y))
            painter.drawLine(QtCore.QPointF(7.8, y), QtCore.QPointF(16.0, y))
    elif kind == "network":
        painter.drawEllipse(QtCore.QRectF(3.0, 3.0, 14.0, 14.0))
        painter.drawEllipse(QtCore.QRectF(6.8, 3.0, 6.4, 14.0))
        painter.drawLine(QtCore.QPointF(3.2, 10.0), QtCore.QPointF(16.8, 10.0))
    elif kind == "grid":
        painter.drawRoundedRect(QtCore.QRectF(3.5, 3.5, 5.2, 5.2), 1.2, 1.2)
        painter.drawRoundedRect(QtCore.QRectF(11.3, 3.5, 5.2, 5.2), 1.2, 1.2)
        painter.drawRoundedRect(QtCore.QRectF(3.5, 11.3, 5.2, 5.2), 1.2, 1.2)
        painter.drawRoundedRect(QtCore.QRectF(11.3, 11.3, 5.2, 5.2), 1.2, 1.2)
    else:  # chip / hardware
        painter.drawRoundedRect(QtCore.QRectF(5.5, 5.5, 9.0, 9.0), 1.6, 1.6)
        for pos in (7.8, 12.2):
            painter.drawLine(QtCore.QPointF(pos, 3.0), QtCore.QPointF(pos, 5.5))
            painter.drawLine(QtCore.QPointF(pos, 14.5), QtCore.QPointF(pos, 17.0))
            painter.drawLine(QtCore.QPointF(3.0, pos), QtCore.QPointF(5.5, pos))
            painter.drawLine(QtCore.QPointF(14.5, pos), QtCore.QPointF(17.0, pos))

    painter.end()
    return QtGui.QIcon(pixmap)


class Ui_MainWindow(object):
    def setupUi(self, MainWindow: QtWidgets.QMainWindow):
        from hwinfo_page import HwinInfoWidget

        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(1140, 640)
        MainWindow.setMinimumSize(QtCore.QSize(920, 560))
        MainWindow.setWindowTitle("Yandex Tool 3.2")

        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        MainWindow.setCentralWidget(self.centralwidget)

        self.mainShellLayout = QtWidgets.QHBoxLayout(self.centralwidget)
        self.mainShellLayout.setContentsMargins(0, 0, 0, 0)
        self.mainShellLayout.setSpacing(0)

        # Левая панель навигации
        self.sidebarFrame = QtWidgets.QFrame(self.centralwidget)
        self.sidebarFrame.setObjectName("sidebarFrame")
        self.sidebarFrame.setFixedWidth(205)

        self.sidebarLayout = QtWidgets.QVBoxLayout(self.sidebarFrame)
        self.sidebarLayout.setContentsMargins(14, 20, 14, 16)
        self.sidebarLayout.setSpacing(8)

        self.navSectionLabel = QtWidgets.QLabel("РАЗДЕЛЫ", self.sidebarFrame)
        self.navSectionLabel.setObjectName("navSectionLabel")
        self.sidebarLayout.addWidget(self.navSectionLabel)

        self.navToolsBtn = QtWidgets.QPushButton("  Утилиты", self.sidebarFrame)
        self.navToolsBtn.setObjectName("navToolsBtn")
        self.navToolsBtn.setProperty("navButton", True)
        self.navToolsBtn.setProperty("active", True)
        self.navToolsBtn.setCursor(QtGui.QCursor(QtCore.Qt.CursorShape.PointingHandCursor))
        self.navToolsBtn.setIconSize(QtCore.QSize(18, 18))

        self.navHwinfoBtn = QtWidgets.QPushButton("  HWIN INFO", self.sidebarFrame)
        self.navHwinfoBtn.setObjectName("navHwinfoBtn")
        self.navHwinfoBtn.setProperty("navButton", True)
        self.navHwinfoBtn.setProperty("active", False)
        self.navHwinfoBtn.setCursor(QtGui.QCursor(QtCore.Qt.CursorShape.PointingHandCursor))
        self.navHwinfoBtn.setIconSize(QtCore.QSize(18, 18))

        self.sidebarLayout.addWidget(self.navToolsBtn)
        self.sidebarLayout.addWidget(self.navHwinfoBtn)
        self.sidebarLayout.addStretch()

        self.mainShellLayout.addWidget(self.sidebarFrame)

        # Стек страниц: 0 — утилиты, 1 — HWIN INFO
        self.stackedWidget = QtWidgets.QStackedWidget(self.centralwidget)
        self.stackedWidget.setObjectName("stackedWidget")
        self.mainShellLayout.addWidget(self.stackedWidget, stretch=1)

        # --- Страница 0: основное окно ---
        self.toolsPage = QtWidgets.QWidget()
        self.toolsPage.setObjectName("toolsPage")
        self.rootLayout = QtWidgets.QVBoxLayout(self.toolsPage)
        self.rootLayout.setContentsMargins(24, 20, 24, 16)
        self.rootLayout.setSpacing(14)

        # 1. Верхняя панель
        self.headerCard = QtWidgets.QFrame(self.toolsPage)
        self.headerCard.setObjectName("headerCard")
        self.headerLayout = QtWidgets.QHBoxLayout(self.headerCard)
        self.headerLayout.setContentsMargins(20, 16, 20, 16)
        self.headerLayout.setSpacing(14)

        self.brandBadge = QtWidgets.QLabel(self.headerCard)
        self.brandBadge.setObjectName("brandBadge")
        self.brandBadge.setText("3.2")
        self.brandBadge.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.brandBadge.setFixedHeight(30)

        self.safeModeBtn = QtWidgets.QPushButton(self.headerCard)
        self.safeModeBtn.setObjectName("safeModeBtn")
        self.safeModeBtn.setText(" Безопасный режим")
        self.safeModeBtn.setToolTip("Настроить однократную перезагрузку в безопасный режим (safeboot.py)")
        self.safeModeBtn.setCursor(QtGui.QCursor(QtCore.Qt.CursorShape.PointingHandCursor))
        self.safeModeBtn.setIconSize(QtCore.QSize(16, 16))
        self.safeModeBtn.setFixedHeight(30)

        self.titleBlock = QtWidgets.QVBoxLayout()
        self.titleBlock.setSpacing(2)

        self.titleRow = QtWidgets.QHBoxLayout()
        self.titleRow.setSpacing(10)
        self.label = QtWidgets.QLabel(self.headerCard)
        self.label.setObjectName("titleLabel")
        self.label.setText("YANDEX TOOL")
        self.titleRow.addWidget(self.label)
        self.titleRow.addWidget(self.brandBadge)
        self.titleRow.addWidget(self.safeModeBtn)
        self.titleRow.addStretch()

        self.subtitleLabel = QtWidgets.QLabel(self.headerCard)
        self.subtitleLabel.setObjectName("subtitleLabel")
        self.subtitleLabel.setText(
            "Yandex Tool 3.2 • Перед удалением рекомендуется войти в безопасный режим"
        )

        self.titleBlock.addLayout(self.titleRow)
        self.titleBlock.addWidget(self.subtitleLabel)

        self.themeToggleBtn = QtWidgets.QPushButton(self.headerCard)
        self.themeToggleBtn.setObjectName("themeToggleBtn")
        self.themeToggleBtn.setCursor(QtGui.QCursor(QtCore.Qt.CursorShape.PointingHandCursor))
        self.themeToggleBtn.setIconSize(QtCore.QSize(18, 18))

        self.headerLayout.addLayout(self.titleBlock, stretch=1)
        self.headerLayout.addWidget(self.themeToggleBtn, alignment=QtCore.Qt.AlignmentFlag.AlignVCenter)
        self.rootLayout.addWidget(self.headerCard)

        # 2. Блок фильтра для Everything
        self.copyCard = QtWidgets.QFrame(self.toolsPage)
        self.copyCard.setObjectName("copyCard")
        self.copyLayout = QtWidgets.QHBoxLayout(self.copyCard)
        self.copyLayout.setContentsMargins(20, 16, 20, 16)
        self.copyLayout.setSpacing(20)

        self.copyTextBlock = QtWidgets.QVBoxLayout()
        self.copyTextBlock.setSpacing(4)

        self.copyTitleLabel = QtWidgets.QLabel(self.copyCard)
        self.copyTitleLabel.setObjectName("copyTitleLabel")
        self.copyTitleLabel.setText("Фильтр поиска остаточных файлов для Everything")

        self.label_2 = QtWidgets.QLabel(self.copyCard)
        self.label_2.setObjectName("label_2")
        self.label_2.setWordWrap(True)
        self.label_2.setText(
            "Готовый текст для удаления: Opera, NextRP, Yandex, Opera GX, "
            "MediaGet, uTorrent, 360 Total Security, Avast Antivirus, Firefox и их производных (WaterFox и т.п.)."
        )

        self.copyTextBlock.addWidget(self.copyTitleLabel)
        self.copyTextBlock.addWidget(self.label_2)

        self.TextCopy = QtWidgets.QPushButton(self.copyCard)
        self.TextCopy.setObjectName("TextCopy")
        self.TextCopy.setCursor(QtGui.QCursor(QtCore.Qt.CursorShape.PointingHandCursor))
        self.TextCopy.setMinimumSize(QtCore.QSize(260, 44))
        self.TextCopy.setIconSize(QtCore.QSize(18, 18))
        self.TextCopy.setText("Скопировать текст для Everything")

        self.copyLayout.addLayout(self.copyTextBlock, stretch=1)
        self.copyLayout.addWidget(self.TextCopy, alignment=QtCore.Qt.AlignmentFlag.AlignVCenter)
        self.rootLayout.addWidget(self.copyCard)

        # 3. Сетка основных инструментов (9 кнопок, 3x3)
        self.toolsCard = QtWidgets.QFrame(self.toolsPage)
        self.toolsCard.setObjectName("toolsCard")
        self.toolsCardLayout = QtWidgets.QVBoxLayout(self.toolsCard)
        self.toolsCardLayout.setContentsMargins(20, 16, 20, 20)
        self.toolsCardLayout.setSpacing(12)

        self.sectionLabel = QtWidgets.QLabel(self.toolsCard)
        self.sectionLabel.setObjectName("sectionLabel")
        self.sectionLabel.setText("Утилиты диагностики и удаления")
        self.toolsCardLayout.addWidget(self.sectionLabel)

        self.gridLayout = QtWidgets.QGridLayout()
        self.gridLayout.setSpacing(12)
        self.toolsCardLayout.addLayout(self.gridLayout)

        self.pushButton_11 = self._create_tool_button("Uninstall Tool", "soft/Uninstall Tool/UninstallToolPortable.exe", "pushButton_11")
        self.pushButton_9 = self._create_tool_button("RKill", "soft/Rkill.exe", "pushButton_9")
        self.pushButton_7 = self._create_tool_button("System Informer", "soft/System Informer/SystemInformer.exe", "pushButton_7")
        self.pushButton_8 = self._create_tool_button("Simple Unlocker", "soft/SimpleUnlocker/SU.exe", "pushButton_8")
        self.pushButton_4 = self._create_tool_button("Everything", "soft/Everything/Everything.exe", "pushButton_4")
        self.pushButton_6 = self._create_tool_button("Recovery Kit", "soft/RecoveryKit.exe", "pushButton_6")
        self.pushButton_3 = self._create_tool_button("Autoruns", "soft/AutoRUns/Autoruns64.exe", "pushButton_3")
        self.pushButton_5 = self._create_tool_button("IOBit Unlocker", "soft/IObit Unlocker/IObitUnlocker.exe", "pushButton_5")
        self.pushButton = self._create_tool_button("Wireshark", "soft/WiresharkPortable64/WiresharkPortable64.exe", "pushButton")

        self._tool_specs = [
            (self.pushButton_11, "trash", 0, 0),
            (self.pushButton_9, "bolt", 0, 1),
            (self.pushButton_7, "pulse", 0, 2),
            (self.pushButton_8, "unlock", 1, 0),
            (self.pushButton_4, "search", 1, 1),
            (self.pushButton_6, "search", 1, 2),
            (self.pushButton_3, "list", 2, 0),
            (self.pushButton_5, "unlock", 2, 1),
            (self.pushButton, "network", 2, 2),
        ]

        for btn, _icon_kind, row, col in self._tool_specs:
            self.gridLayout.addWidget(btn, row, col)

        for col in range(3):
            self.gridLayout.setColumnStretch(col, 1)
        for row in range(3):
            self.gridLayout.setRowStretch(row, 1)

        self.rootLayout.addWidget(self.toolsCard, stretch=1)
        self.stackedWidget.addWidget(self.toolsPage)

        # --- Страница 1: HWIN INFO ---
        self.hwinfoPage = HwinInfoWidget(self.stackedWidget)
        self.stackedWidget.addWidget(self.hwinfoPage)

        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        self.statusbar.setSizeGripEnabled(True)
        MainWindow.setStatusBar(self.statusbar)

        self.apply_theme(MainWindow, "light")

    def _create_tool_button(self, title: str, rel_path: str, object_name: str) -> QtWidgets.QPushButton:
        btn = QtWidgets.QPushButton(self.toolsCard)
        btn.setObjectName(object_name)
        btn.setText(f"  {title}")
        btn.setToolTip(f"Запустить {title} ({rel_path})")
        btn.setProperty("toolButton", True)
        btn.setCursor(QtGui.QCursor(QtCore.Qt.CursorShape.PointingHandCursor))
        btn.setIconSize(QtCore.QSize(20, 20))
        btn.setMinimumHeight(56)
        btn.setSizePolicy(
            QtWidgets.QSizePolicy.Policy.Expanding,
            QtWidgets.QSizePolicy.Policy.Expanding,
        )
        return btn

    def set_active_page(self, index: int):
        is_tools = index == 0
        self.navToolsBtn.setProperty("active", is_tools)
        self.navHwinfoBtn.setProperty("active", not is_tools)
        for btn in (self.navToolsBtn, self.navHwinfoBtn):
            btn.style().unpolish(btn)
            btn.style().polish(btn)

    def apply_theme(self, MainWindow: QtWidgets.QMainWindow, theme_name: str, is_copied: bool = False):
        palette = THEMES.get(theme_name, THEMES["light"])
        MainWindow.setStyleSheet(build_stylesheet(theme_name))

        self.navToolsBtn.setIcon(create_tool_icon("grid", palette["accent"]))
        self.navHwinfoBtn.setIcon(create_tool_icon("chip", palette["accent"]))
        self.safeModeBtn.setIcon(create_tool_icon("shield", palette["accent"]))

        self.themeToggleBtn.setIcon(create_theme_icon(theme_name, palette["text"]))
        if theme_name == "dark":
            self.themeToggleBtn.setText(" Светлая тема")
            self.themeToggleBtn.setToolTip("Переключиться на светлую тему")
        else:
            self.themeToggleBtn.setText(" Тёмная тема")
            self.themeToggleBtn.setToolTip("Переключиться на тёмную тему")

        self.TextCopy.setIcon(create_copy_icon(palette["accent_text"], copied=is_copied))

        for btn, icon_kind, _r, _c in self._tool_specs:
            btn.setIcon(create_tool_icon(icon_kind, palette["accent"]))

        self.hwinfoPage.apply_theme(theme_name)


if __name__ == "__main__":
    import sys

    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec())