import sys
import os
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtCore import Slot, QTimer
from PySide6.QtGui import QClipboard
from PySide6.QtCore import Slot
from utils_ui_new import Ui_MainWindow
from pathlib import Path


class MainWindow(QMainWindow):
    def __init__(self): 
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.base_dir = Path(__file__).resolve().parent
        self.uninstall_tool_path = self.base_dir / "soft" / "Uninstall Tool" / "UninstallToolPortable.exe"
        self.microsoft1 = self.base_dir / "soft" / "MUninstall.meta.diagcab"
        self.rkill1 = self.base_dir / "soft" / "Rkill.exe"
        self.avz1 = self.base_dir / "soft" / "avz4" / "avz.exe"
        self.processe1 = self.base_dir / "soft" / "ProcessExlplorer" / "procexp64.exe"
        self.simpleunlocker1 = self.base_dir / "soft" / "SimpleUnlocker" / "SU.exe"
        self.everything1 = self.base_dir / "soft" / "Everything" / "Everything.exe"
        self.ultrasearch1 = self.base_dir / "soft" / "UltraSearch" / "UltraSearch.exe"
        self.autoruns1 = self.base_dir / "soft" / "AutoRUns" / "Autoruns64.exe"
        self.iobit1 = self.base_dir / "soft" / "IObit Unlocker" / "IObitUnlocker.exe"
        self.wireshark1 = self.base_dir / "soft" / "WiresharkPortable64" / "WiresharkPortable64.exe"
        self.HWIN1 = self.base_dir / "soft" / "HWiNFO64.exe"
        self
        
        
        self.ui.pushButton_11.clicked.connect(self.unistall_tool)
        self.ui.pushButton_10.clicked.connect(self.avz)
        self.ui.pushButton_12.clicked.connect(self.microsoft)
        self.ui.pushButton_9.clicked.connect(self.rkill)
        self.ui.pushButton_7.clicked.connect(self.processe)
        self.ui.pushButton_8.clicked.connect(self.simpleunlocker)
        self.ui.pushButton_4.clicked.connect(self.everything)
        self.ui.pushButton_6.clicked.connect(self.ultrasearch)
        self.ui.pushButton_3.clicked.connect(self.autoruns)
        self.ui.pushButton_5.clicked.connect(self.iobit)
        self.ui.pushButton.clicked.connect(self.wireshark)
        self.ui.pushButton_2.clicked.connect(self.HWIN)
        self.ui.TextCopy.clicked.connect(self.copy_text_for_everything)

    @Slot()
    def copy_text_for_everything(self):
        
        text_to_copy = """yandex | browser.exe | яндекс | "Total Security" | 131.0.5877.24 | .opera | opera.exe | OperaStable | .opdownload | mediaget-installer-tmp | MediaGet2 | 6199e10a-7b64-488d-ad21-149fa5503312 | YaPin | "Yandex\BrowserManager" | Mozilla | Firefox | "Opera Software" | "Opera Stable" | nextrp | "Avast Software" | "Avast Software\icarus" | "Avast Software\Browser" | "Avast Software\Subscriptions" | "Avast Software\Avast" | "Avast Software\Avast\gui_resources" | "uTorrent Web" | uTorrent | "Opera GX" | ReportArchive\AppCrash_utweb_installer._2fe71f414939ffcebf0b062e26dc2a991afa12_68963e67_4ee52848-931b-49e0-aa00-ee1f90b176fe | BitTorrentHelper | mfc140 | "360\Total Security" | "NEXTRP Launcher" | "NEXTRP Launcher\extras" """
        
        clipboard = QApplication.clipboard()
        clipboard.setText(text_to_copy)
        
        
        original_text = self.ui.TextCopy.text()
        self.ui.TextCopy.setText("СКОПИРОВАНО!")
        QTimer.singleShot(1500, lambda: self.ui.TextCopy.setText(original_text))   
        
    @Slot()
    def unistall_tool(self): 
        try:
            os.startfile(str(self.uninstall_tool_path))
        except Exception as e:
            print(f"Ошибка запуска: {e}")
            
    @Slot()
    def microsoft(self): 
        try:
            os.startfile(str(self.microsoft1))
        except Exception as e:
            print(f"Ошибка запуска: {e}")
            
    @Slot()
    def rkill(self): 
        try:
            os.startfile(str(self.rkill1))
        except Exception as e:
            print(f"Ошибка запуска: {e}")
            
    @Slot()
    def avz(self): 
        try:
            os.startfile(str(self.avz1))
        except Exception as e:
            print(f"Ошибка запуска: {e}")
            
    @Slot()
    def processe(self): 
        try:
            os.startfile(str(self.processe1))
        except Exception as e:
            print(f"Ошибка запуска: {e}")
            
    @Slot()
    def simpleunlocker(self): 
        try:
            os.startfile(str(self.simpleunlocker1))
        except Exception as e:
            print(f"Ошибка запуска: {e}")
            
    @Slot()
    def everything(self): 
        try:
            os.startfile(str(self.everything1))
        except Exception as e:
            print(f"Ошибка запуска: {e}")
            
    @Slot()
    def ultrasearch(self): 
        try:
            os.startfile(str(self.ultrasearch1))
        except Exception as e:
            print(f"Ошибка запуска: {e}")
            
    @Slot()
    def autoruns(self): 
        try:
            os.startfile(str(self.autoruns1))
        except Exception as e:
            print(f"Ошибка запуска: {e}")
            
    @Slot()
    def iobit(self): 
        try:
            os.startfile(str(self.iobit1))
        except Exception as e:
            print(f"Ошибка запуска: {e}")
            
    @Slot()
    def wireshark(self): 
        try:
            os.startfile(str(self.wireshark1))
        except Exception as e:
            print(f"Ошибка запуска: {e}")
            
    @Slot()
    def HWIN(self): 
        try:
            os.startfile(str(self.HWIN1))
        except Exception as e:
            print(f"Ошибка запуска: {e}")
    
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow() 
    window.show()           
    sys.exit(app.exec())