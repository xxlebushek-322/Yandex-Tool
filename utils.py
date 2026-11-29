import ctypes
import os
import subprocess
import sys
from pathlib import Path

from PySide6.QtCore import QSettings, QTimer, Slot
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QApplication, QMainWindow, QMessageBox

from utils_ui_new import Ui_MainWindow, create_copy_icon, THEMES


EVERYTHING_FILTER_TEXT = (
    r"""yandex | browser.exe | яндекс | "Total Security" | 131.0.5877.24 | .opera | opera.exe | """
    r"""OperaStable | .opdownload | mediaget-installer-tmp | MediaGet2 | """
    r"""6199e10a-7b64-488d-ad21-149fa5503312 | YaPin | "Yandex\BrowserManager" | Mozilla | Firefox | """
    r""""Opera Software" | "Opera Stable" | nextrp | "Avast Software" | "Avast Software\icarus" | """
    r""""Avast Software\Browser" | "Avast Software\Subscriptions" | "Avast Software\Avast" | """
    r""""Avast Software\Avast\gui_resources" | "uTorrent Web" | uTorrent | "Opera GX" | """
    r"""ReportArchive\AppCrash_utweb_installer._2fe71f414939ffcebf0b062e26dc2a991afa12_68963e67_4ee52848-931b-49e0-aa00-ee1f90b176fe | """
    r"""BitTorrentHelper | mfc140 | "360\Total Security" | "NEXTRP Launcher" | "NEXTRP Launcher\extras" """
)


def _get_app_dir() -> Path:
    """Папка рядом с .exe (при сборке) или рядом с utils.py (при обычном запуске)."""
    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent
    return Path(__file__).resolve().parent


def _find_app_icon() -> QIcon | None:
    search_dirs = []
    if hasattr(sys, "_MEIPASS"):
        search_dirs.append(Path(sys._MEIPASS))
    search_dirs.append(_get_app_dir())

    for directory in search_dirs:
        for filename in ("icon.ico", "yandex.ico", "icon.png", "yandex.png"):
            candidate = directory / filename
            if candidate.exists():
                return QIcon(str(candidate))
    return None


def _run_safeboot_mode() -> int:
    """Запуск встроенного модуля safeboot.py из одного exe-файла."""
    import safeboot

    allocated_console = False
    if sys.platform == "win32" and safeboot.is_admin():
        kernel32 = ctypes.windll.kernel32
        if kernel32.GetConsoleWindow() == 0:
            kernel32.AllocConsole()
            kernel32.SetConsoleTitleW("Безопасный режим — Yandex Tool")
            allocated_console = True
        sys.stdin = open("CONIN$", "r", encoding="utf-8", errors="replace")
        sys.stdout = open("CONOUT$", "w", encoding="utf-8", errors="replace")
        sys.stderr = open("CONOUT$", "w", encoding="utf-8", errors="replace")

    elevated_window = safeboot.ELEVATED_FLAG in sys.argv[1:]
    exit_code = 0
    need_pause = elevated_window or allocated_console

    try:
        exit_code, need_pause = safeboot.main()
    except Exception as exc:
        print(f"Ошибка: {exc}", file=sys.stderr)
        exit_code = 1
        need_pause = elevated_window or allocated_console
    finally:
        if (elevated_window or allocated_console) and need_pause and sys.stdin is not None:
            try:
                input("\nНажмите Enter для выхода...")
            except EOFError:
                pass

    return exit_code


class MainWindow(QMainWindow):
    COPY_BUTTON_DEFAULT_TEXT = "Скопировать текст для Everything"
    COPY_BUTTON_COPIED_TEXT = "Скопировано!"

    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        icon = _find_app_icon()
        if icon is not None:
            self.setWindowIcon(icon)

        self.base_dir = _get_app_dir()
        self.safeboot_path = self.base_dir / "safeboot.py"
        self.uninstall_tool_path = self.base_dir / "soft" / "Uninstall Tool" / "UninstallToolPortable.exe"
        self.rkill1 = self.base_dir / "soft" / "Rkill.exe"
        self.processe1 = self.base_dir / "soft" / "System Informer" / "SystemInformer.exe"
        self.simpleunlocker1 = self.base_dir / "soft" / "SimpleUnlocker" / "SU.exe"
        self.everything1 = self.base_dir / "soft" / "Everything" / "Everything.exe"
        self.ultrasearch1 = self.base_dir / "soft" / "RecoveryKit.exe"
        self.autoruns1 = self.base_dir / "soft" / "AutoRUns" / "Autoruns64.exe"
        self.iobit1 = self.base_dir / "soft" / "IObit Unlocker" / "IObitUnlocker.exe"
        self.wireshark1 = self.base_dir / "soft" / "WiresharkPortable64" / "WiresharkPortable64.exe"

        self.settings = QSettings("YandexTool", "YandexTool31")
        saved_theme = self.settings.value("theme", "light")
        self.current_theme = saved_theme if saved_theme in THEMES else "light"
        self._is_copied = False

        self._copy_reset_timer = QTimer(self)
        self._copy_reset_timer.setSingleShot(True)
        self._copy_reset_timer.timeout.connect(self._reset_copy_button)

        self.apply_theme(self.current_theme)

        self.ui.navToolsBtn.clicked.connect(lambda: self.switch_page(0))
        self.ui.navHwinfoBtn.clicked.connect(lambda: self.switch_page(1))
        self.ui.hwinfoPage.statusMessage.connect(self._on_hwinfo_status)

        self.ui.themeToggleBtn.clicked.connect(self.toggle_theme)
        self.ui.safeModeBtn.clicked.connect(self.launch_safe_mode)
        self.ui.TextCopy.clicked.connect(self.copy_text_for_everything)

        self.ui.pushButton_11.clicked.connect(self.unistall_tool)
        self.ui.pushButton_9.clicked.connect(self.rkill)
        self.ui.pushButton_7.clicked.connect(self.processe)
        self.ui.pushButton_8.clicked.connect(self.simpleunlocker)
        self.ui.pushButton_4.clicked.connect(self.everything)
        self.ui.pushButton_6.clicked.connect(self.ultrasearch)
        self.ui.pushButton_3.clicked.connect(self.autoruns)
        self.ui.pushButton_5.clicked.connect(self.iobit)
        self.ui.pushButton.clicked.connect(self.wireshark)

        self.statusBar().showMessage("Готово к работе")

    @Slot(int)
    def switch_page(self, index: int):
        self.ui.stackedWidget.setCurrentIndex(index)
        self.ui.set_active_page(index)
        if index == 1:
            self.ui.hwinfoPage.ensure_loaded()
        else:
            self.statusBar().showMessage("Готово к работе", 2000)

    @Slot(str, int)
    def _on_hwinfo_status(self, message: str, timeout: int):
        self.statusBar().showMessage(message, timeout)

    def apply_theme(self, theme_name: str):
        self.current_theme = theme_name if theme_name in THEMES else "light"
        self.ui.apply_theme(self, self.current_theme, is_copied=self._is_copied)

    @Slot()
    def toggle_theme(self):
        next_theme = "dark" if self.current_theme == "light" else "light"
        self.apply_theme(next_theme)
        self.settings.setValue("theme", self.current_theme)
        theme_label = "тёмная" if self.current_theme == "dark" else "светлая"
        self.statusBar().showMessage(f"Включена {theme_label} тема", 2500)

    def _set_copy_button_state(self, copied: bool):
        self._is_copied = copied
        self.ui.TextCopy.setText(self.COPY_BUTTON_COPIED_TEXT if copied else self.COPY_BUTTON_DEFAULT_TEXT)
        self.ui.TextCopy.setProperty("copied", copied)
        self.ui.TextCopy.style().unpolish(self.ui.TextCopy)
        self.ui.TextCopy.style().polish(self.ui.TextCopy)
        palette = THEMES[self.current_theme]
        self.ui.TextCopy.setIcon(create_copy_icon(palette["accent_text"], copied=copied))

    @Slot()
    def _reset_copy_button(self):
        self._set_copy_button_state(False)

    @Slot()
    def copy_text_for_everything(self):
        clipboard = QApplication.clipboard()
        clipboard.setText(EVERYTHING_FILTER_TEXT)

        self._set_copy_button_state(True)
        self._copy_reset_timer.start(1500)
        self.statusBar().showMessage("Фильтр для Everything скопирован в буфер обмена", 3000)

    @Slot()
    def launch_safe_mode(self):
        if sys.platform != "win32":
            QMessageBox.warning(
                self,
                "Неподдерживаемая ОС",
                "Перезагрузка в безопасный режим поддерживается только в Windows.",
            )
            return

        try:
            if getattr(sys, "frozen", False):
                cmd = [sys.executable, "--safeboot"]
                creationflags = 0
            else:
                if not self.safeboot_path.exists():
                    self.statusBar().showMessage("Файл не найден: safeboot.py", 4000)
                    QMessageBox.warning(
                        self,
                        "Файл не найден",
                        f"Не удалось найти скрипт «safeboot.py».\n\nОжидаемый путь:\n{self.safeboot_path}",
                    )
                    return

                exe_path = Path(sys.executable)
                if exe_path.name.lower() == "pythonw.exe":
                    console_python = exe_path.with_name("python.exe")
                    if console_python.exists():
                        exe_path = console_python
                cmd = [str(exe_path), str(self.safeboot_path)]
                creationflags = getattr(subprocess, "CREATE_NEW_CONSOLE", 0)

            subprocess.Popen(cmd, cwd=str(self.base_dir), creationflags=creationflags)
            self.statusBar().showMessage("Запущено: Безопасный режим", 3000)
        except Exception as e:
            self.statusBar().showMessage("Ошибка запуска: Безопасный режим", 4000)
            QMessageBox.critical(
                self,
                "Ошибка запуска",
                f"Не удалось запустить безопасный режим.\n\nПричина: {e}",
            )

    def _launch_tool(self, path: Path, tool_name: str):
        if not path.exists():
            self.statusBar().showMessage(f"Файл не найден: {path.name}", 4000)
            QMessageBox.warning(
                self,
                "Файл не найден",
                f"Не удалось найти утилиту «{tool_name}».\n\nОжидаемый путь:\n{path}",
            )
            return

        try:
            if hasattr(os, "startfile"):
                os.startfile(str(path))
            else:
                raise OSError("Функция os.startfile поддерживается только в Windows.")
            self.statusBar().showMessage(f"Запущено: {tool_name}", 3000)
        except Exception as e:
            self.statusBar().showMessage(f"Ошибка запуска: {tool_name}", 4000)
            QMessageBox.critical(
                self,
                "Ошибка запуска",
                f"Не удалось запустить «{tool_name}».\n\nПричина: {e}",
            )

    @Slot()
    def unistall_tool(self):
        self._launch_tool(self.uninstall_tool_path, "Uninstall Tool")

    @Slot()
    def rkill(self):
        self._launch_tool(self.rkill1, "RKill")

    @Slot()
    def processe(self):
        self._launch_tool(self.processe1, "Process Hacker")

    @Slot()
    def simpleunlocker(self):
        self._launch_tool(self.simpleunlocker1, "Simple Unlocker")

    @Slot()
    def everything(self):
        self._launch_tool(self.everything1, "Everything")

    @Slot()
    def ultrasearch(self):
        self._launch_tool(self.ultrasearch1, "Ultra Search")

    @Slot()
    def autoruns(self):
        self._launch_tool(self.autoruns1, "Autoruns")

    @Slot()
    def iobit(self):
        self._launch_tool(self.iobit1, "IOBit Unlocker")

    @Slot()
    def wireshark(self):
        self._launch_tool(self.wireshark1, "Wireshark")


if __name__ == "__main__":
    if "--safeboot" in sys.argv[1:]:
        raise SystemExit(_run_safeboot_mode())

    if sys.platform == "win32":
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("YandexTool.App.3.1")

    app = QApplication(sys.argv)
    app_icon = _find_app_icon()
    if app_icon is not None:
        app.setWindowIcon(app_icon)

    window = MainWindow()
    window.show()
    sys.exit(app.exec())