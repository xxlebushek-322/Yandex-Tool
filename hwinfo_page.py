# -*- coding: utf-8 -*-

from __future__ import annotations

import ctypes
import json
import platform
import subprocess
import sys

from PySide6 import QtCore, QtGui, QtWidgets

from utils_ui_new import THEMES


def _new_canvas(size: int = 20) -> tuple[QtGui.QPixmap, QtGui.QPainter]:
    pixmap = QtGui.QPixmap(size, size)
    pixmap.fill(QtCore.Qt.GlobalColor.transparent)
    painter = QtGui.QPainter(pixmap)
    painter.setRenderHint(QtGui.QPainter.RenderHint.Antialiasing, True)
    return pixmap, painter


def _make_pen(color: str, width: float = 1.7) -> QtGui.QPen:
    pen = QtGui.QPen(QtGui.QColor(color), width)
    pen.setCapStyle(QtCore.Qt.PenCapStyle.RoundCap)
    pen.setJoinStyle(QtCore.Qt.PenJoinStyle.RoundJoin)
    return pen


def create_hw_icon(kind: str, color: str, size: int = 20) -> QtGui.QIcon:
    pixmap, painter = _new_canvas(size)
    painter.setPen(_make_pen(color, 1.7))

    if kind == "cpu":
        painter.drawRoundedRect(QtCore.QRectF(5.5, 5.5, 9.0, 9.0), 1.6, 1.6)
        painter.drawRect(QtCore.QRectF(8.0, 8.0, 4.0, 4.0))
        for pos in (7.8, 12.2):
            painter.drawLine(QtCore.QPointF(pos, 2.8), QtCore.QPointF(pos, 5.5))
            painter.drawLine(QtCore.QPointF(pos, 14.5), QtCore.QPointF(pos, 17.2))
            painter.drawLine(QtCore.QPointF(2.8, pos), QtCore.QPointF(5.5, pos))
            painter.drawLine(QtCore.QPointF(14.5, pos), QtCore.QPointF(17.2, pos))
    elif kind == "gpu":
        painter.drawRoundedRect(QtCore.QRectF(2.8, 4.5, 14.4, 9.8), 1.8, 1.8)
        painter.drawEllipse(QtCore.QRectF(6.2, 6.7, 5.2, 5.2))
        painter.drawLine(QtCore.QPointF(13.5, 7.2), QtCore.QPointF(15.0, 7.2))
        painter.drawLine(QtCore.QPointF(13.5, 10.0), QtCore.QPointF(15.0, 10.0))
        painter.drawLine(QtCore.QPointF(6.0, 14.3), QtCore.QPointF(6.0, 16.6))
        painter.drawLine(QtCore.QPointF(10.0, 14.3), QtCore.QPointF(10.0, 16.6))
    elif kind == "ram":
        painter.drawRoundedRect(QtCore.QRectF(2.8, 6.0, 14.4, 6.8), 1.5, 1.5)
        for x in (5.2, 8.8, 12.4):
            painter.drawRect(QtCore.QRectF(x, 8.0, 2.2, 2.8))
        for x in (4.5, 7.2, 10.0, 12.8, 15.5):
            painter.drawLine(QtCore.QPointF(x, 12.8), QtCore.QPointF(x, 15.4))
    elif kind == "board":
        painter.drawRoundedRect(QtCore.QRectF(3.2, 3.2, 13.6, 13.6), 1.8, 1.8)
        painter.drawRoundedRect(QtCore.QRectF(5.6, 5.6, 5.2, 5.2), 1.0, 1.0)
        painter.drawLine(QtCore.QPointF(13.4, 5.6), QtCore.QPointF(13.4, 11.0))
        painter.drawLine(QtCore.QPointF(5.6, 13.6), QtCore.QPointF(14.2, 13.6))
    elif kind == "drive":
        painter.drawRoundedRect(QtCore.QRectF(3.2, 4.5, 13.6, 11.0), 2.0, 2.0)
        painter.drawLine(QtCore.QPointF(3.5, 11.8), QtCore.QPointF(16.5, 11.8))
        painter.drawEllipse(QtCore.QRectF(12.6, 13.0, 1.6, 1.6))
        painter.drawLine(QtCore.QPointF(5.6, 13.8), QtCore.QPointF(9.5, 13.8))
    elif kind == "refresh":
        painter.drawArc(QtCore.QRectF(4.0, 4.0, 12.0, 12.0), 35 * 16, 285 * 16)
        painter.drawLine(QtCore.QPointF(14.6, 4.2), QtCore.QPointF(15.2, 7.2))
        painter.drawLine(QtCore.QPointF(15.2, 7.2), QtCore.QPointF(12.2, 7.0))
    else:
        painter.drawEllipse(QtCore.QRectF(3.5, 3.5, 13.0, 13.0))

    painter.end()
    return QtGui.QIcon(pixmap)


def build_hwinfo_stylesheet(theme_name: str) -> str:
    p = THEMES.get(theme_name, THEMES["light"])
    return f"""
    QWidget#hwinfoPage {{
        background-color: transparent;
        color: {p["text"]};
        font-family: "Segoe UI", sans-serif;
    }}

    QFrame#hwHeaderCard, QFrame#hwSectionCard {{
        background-color: {p["surface"]};
        border: 1px solid {p["border"]};
        border-radius: 14px;
    }}

    QLabel#hwTitleLabel {{
        font-size: 22px;
        font-weight: 700;
        letter-spacing: 0.4px;
        color: {p["text"]};
    }}

    QLabel#hwBadge {{
        background-color: {p["badge_bg"]};
        color: {p["badge_text"]};
        border-radius: 8px;
        padding: 4px 9px;
        font-size: 12px;
        font-weight: 700;
    }}

    QLabel#hwSubtitleLabel {{
        font-size: 13px;
        font-weight: 400;
        color: {p["text_muted"]};
    }}

    QLabel#hwSectionTitle {{
        font-size: 15px;
        font-weight: 700;
        color: {p["text"]};
    }}

    QLabel#hwSubgroupLabel {{
        font-size: 12px;
        font-weight: 700;
        color: {p["accent"]};
        padding-top: 8px;
        padding-bottom: 4px;
    }}

    QFrame#hwRow {{
        background-color: transparent;
        border: none;
        border-bottom: 1px solid {p["border"]};
    }}

    QFrame#hwRowLast {{
        background-color: transparent;
        border: none;
    }}

    QLabel#hwKeyLabel {{
        font-size: 13px;
        font-weight: 400;
        color: {p["text_muted"]};
    }}

    QLabel#hwValLabel {{
        font-size: 13px;
        font-weight: 600;
        color: {p["text"]};
    }}

    QPushButton#hwRefreshBtn, QPushButton#hwCopyBtn {{
        background-color: {p["surface_alt"]};
        color: {p["text"]};
        border: 1px solid {p["border"]};
        border-radius: 10px;
        padding: 8px 14px;
        font-size: 13px;
        font-weight: 600;
    }}
    QPushButton#hwRefreshBtn:hover, QPushButton#hwCopyBtn:hover {{
        background-color: {p["surface_hover"]};
        border-color: {p["border_hover"]};
    }}
    QPushButton#hwRefreshBtn:pressed, QPushButton#hwCopyBtn:pressed {{
        background-color: {p["surface_pressed"]};
    }}
    QPushButton#hwRefreshBtn:disabled {{
        color: {p["text_muted"]};
    }}

    QScrollArea#hwScrollArea {{
        background-color: transparent;
        border: none;
    }}
    QWidget#hwScrollContent {{
        background-color: transparent;
    }}

    QScrollArea#hwScrollArea QScrollBar:vertical {{
        background: transparent;
        width: 8px;
        margin: 2px 0px 2px 2px;
    }}
    QScrollArea#hwScrollArea QScrollBar::handle:vertical {{
        background: {p["border"]};
        border-radius: 4px;
        min-height: 28px;
    }}
    QScrollArea#hwScrollArea QScrollBar::handle:vertical:hover {{
        background: {p["text_muted"]};
    }}
    QScrollArea#hwScrollArea QScrollBar::add-line:vertical,
    QScrollArea#hwScrollArea QScrollBar::sub-line:vertical,
    QScrollArea#hwScrollArea QScrollBar::add-page:vertical,
    QScrollArea#hwScrollArea QScrollBar::sub-page:vertical {{
        background: transparent;
        height: 0px;
    }}
    """


def _clean_str(value: object, fallback: str = "Не указано") -> str:
    if value is None:
        return fallback
    s = str(value).strip()
    if not s or s.lower() in {
        "to be filled by o.e.m.",
        "default string",
        "system product name",
        "system manufacturer",
        "none",
        "null",
        "not specified",
    }:
        return fallback
    return s


def _format_bytes_binary(num_bytes: int | float | None) -> str:
    if not num_bytes or num_bytes <= 0:
        return "Не определено"
    val = float(num_bytes)
    for unit in ("Б", "КБ", "МБ", "ГБ", "ТБ"):
        if val < 1024.0 or unit == "ТБ":
            if unit in ("Б", "КБ"):
                return f"{int(round(val))} {unit}"
            if val >= 100 or abs(val - round(val)) < 0.05:
                return f"{round(val):.0f} {unit}" if abs(val - round(val)) < 0.05 else f"{val:.1f} {unit}"
            return f"{val:.2f} {unit}"
        val /= 1024.0
    return f"{val:.2f} ТБ"


def _format_bytes_storage(num_bytes: int | float | None) -> str:
    if not num_bytes or num_bytes <= 0:
        return "Не определено"
    gib = float(num_bytes) / (1024.0 ** 3)
    if gib >= 1024.0:
        return f"{gib / 1024.0:.2f} ТБ ({gib:.0f} ГБ)"
    return f"{gib:.1f} ГБ"


def _map_memory_type(smbios_type: int | None, legacy_type: int | None) -> str:
    smbios_map = {
        20: "DDR",
        21: "DDR2",
        22: "DDR2 FB-DIMM",
        24: "DDR3",
        26: "DDR4",
        27: "LPDDR",
        28: "LPDDR2",
        29: "LPDDR3",
        30: "LPDDR4",
        34: "DDR5",
        35: "LPDDR5",
    }
    if smbios_type in smbios_map:
        return smbios_map[smbios_type]
    legacy_map = {
        20: "DDR",
        21: "DDR2",
        24: "DDR3",
        26: "DDR4",
    }
    if legacy_type in legacy_map:
        return legacy_map[legacy_type]
    return "Не определено"


def _map_form_factor(code: int | None) -> str:
    mapping = {
        8: "DIMM",
        12: "SODIMM",
        13: "SRIMM",
        15: "FB-DIMM",
    }
    return mapping.get(code or 0, "Не указан")


def _get_live_memory_status() -> tuple[int, int] | None:
    if sys.platform != "win32":
        return None

    class MEMORYSTATUSEX(ctypes.Structure):
        _fields_ = [
            ("dwLength", ctypes.c_ulong),
            ("dwMemoryLoad", ctypes.c_ulong),
            ("ullTotalPhys", ctypes.c_ulonglong),
            ("ullAvailPhys", ctypes.c_ulonglong),
            ("ullTotalPageFile", ctypes.c_ulonglong),
            ("ullAvailPageFile", ctypes.c_ulonglong),
            ("ullTotalVirtual", ctypes.c_ulonglong),
            ("ullAvailVirtual", ctypes.c_ulonglong),
            ("ullAvailExtendedVirtual", ctypes.c_ulonglong),
        ]

    stat = MEMORYSTATUSEX()
    stat.dwLength = ctypes.sizeof(MEMORYSTATUSEX)
    if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(stat)):
        return int(stat.ullTotalPhys), int(stat.ullAvailPhys)
    return None


def collect_system_info() -> dict:
    """Собирает сведения о процессоре, видеокарте, ОЗУ, материнской плате и накопителях."""
    if sys.platform != "win32":
        return {
            "os_summary": f"{platform.node()} • {platform.system()} {platform.release()}",
            "cpu": [
                ("Модель", platform.processor() or "Не определено"),
                ("Архитектура", platform.machine() or "Не определено"),
            ],
            "gpu": [[("Статус", "Подробный сбор доступен только в Windows")]],
            "ram": {
                "summary": [("Статус", "Подробный сбор доступен только в Windows")],
                "modules": [],
            },
            "motherboard": [("Статус", "Подробный сбор доступен только в Windows")],
            "drives": {
                "physical": [[("Статус", "Подробный сбор доступен только в Windows")]],
                "logical": [],
            },
        }

    ps_script = r"""
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$ErrorActionPreference = 'SilentlyContinue'

$os = Get-CimInstance Win32_OperatingSystem | Select-Object -First 1 Caption, Version, BuildNumber, OSArchitecture
$cs = Get-CimInstance Win32_ComputerSystem | Select-Object -First 1 Name, Manufacturer, Model, TotalPhysicalMemory

$cpus = @(Get-CimInstance Win32_Processor | Select-Object Name, Manufacturer, SocketDesignation, NumberOfCores, NumberOfLogicalProcessors, MaxClockSpeed, L2CacheSize, L3CacheSize, AddressWidth)

# Точный объём видеопамяти из реестра (обходим ограничение 4 ГБ у Win32_VideoController.AdapterRAM)
$vramByName = @{}
Get-ItemProperty "HKLM:\SYSTEM\CurrentControlSet\Control\Class\{4d36e968-e325-11ce-bfc1-08002be10318}\0*" | ForEach-Object {
    $desc = $_."DriverDesc"
    $qw = $_."HardwareInformation.qwMemorySize"
    if ($desc -and $null -ne $qw) {
        $qwVal = 0
        if ($qw -is [byte[]] -and $qw.Length -ge 8) {
            $qwVal = [System.BitConverter]::ToInt64($qw, 0)
        } elseif ($qw -is [byte[]] -and $qw.Length -ge 4) {
            $qwVal = [System.BitConverter]::ToUInt32($qw, 0)
        } else {
            try { $qwVal = [int64]$qw } catch { $qwVal = 0 }
        }
        if ($qwVal -gt 0 -and -not $vramByName.ContainsKey($desc)) {
            $vramByName[$desc] = $qwVal
        }
    }
}

$gpus = @(Get-CimInstance Win32_VideoController | ForEach-Object {
    $exactVram = $null
    if ($_.Name -and $vramByName.ContainsKey($_.Name)) {
        $exactVram = $vramByName[$_.Name]
    } elseif ($_.AdapterRAM) {
        $exactVram = [int64]$_.AdapterRAM
    }
    [PSCustomObject]@{
        Name = $_.Name
        AdapterCompatibility = $_.AdapterCompatibility
        DriverVersion = $_.DriverVersion
        VramBytes = $exactVram
        ResX = $_.CurrentHorizontalResolution
        ResY = $_.CurrentVerticalResolution
        RefreshRate = $_.CurrentRefreshRate
        VideoProcessor = $_.VideoProcessor
    }
})

$ramModules = @(Get-CimInstance Win32_PhysicalMemory | Select-Object Manufacturer, Capacity, Speed, ConfiguredClockSpeed, SMBIOSMemoryType, MemoryType, FormFactor, PartNumber, DeviceLocator)
$ramArray = Get-CimInstance Win32_PhysicalMemoryArray | Select-Object -First 1 MemoryDevices, MaxCapacity, MaxCapacityEx

$board = Get-CimInstance Win32_BaseBoard | Select-Object -First 1 Manufacturer, Product, Version, SerialNumber
$bios = Get-CimInstance Win32_BIOS | Select-Object -First 1 Manufacturer, SMBIOSBIOSVersion, ReleaseDate
$biosDate = ''
if ($bios -and $bios.ReleaseDate) {
    try { $biosDate = $bios.ReleaseDate.ToString('dd.MM.yyyy') } catch { $biosDate = '' }
}

$physById = @{}
$physByName = @{}
try {
    Get-PhysicalDisk -ErrorAction Stop | ForEach-Object {
        $info = [PSCustomObject]@{
            MediaType = "$($_.MediaType)"
            BusType = "$($_.BusType)"
            HealthStatus = "$($_.HealthStatus)"
        }
        if ($null -ne $_.DeviceId) { $physById["$($_.DeviceId)"] = $info }
        if ($_.FriendlyName) { $physByName["$($_.FriendlyName)".Trim()] = $info }
    }
} catch {}

$disks = @(Get-CimInstance Win32_DiskDrive | Sort-Object Index | ForEach-Object {
    $idxStr = "$($_.Index)"
    $modelTrim = if ($_.Model) { "$($_.Model)".Trim() } else { '' }
    $extra = $null
    if ($physById.ContainsKey($idxStr)) {
        $extra = $physById[$idxStr]
    } elseif ($modelTrim -and $physByName.ContainsKey($modelTrim)) {
        $extra = $physByName[$modelTrim]
    }
    [PSCustomObject]@{
        Index = $_.Index
        Model = $_.Model
        Size = $_.Size
        InterfaceType = $_.InterfaceType
        WmiMediaType = $_.MediaType
        Status = $_.Status
        MediaType = if ($extra) { $extra.MediaType } else { $null }
        BusType = if ($extra) { $extra.BusType } else { $null }
        HealthStatus = if ($extra) { $extra.HealthStatus } else { $null }
    }
})

$volumes = @(Get-CimInstance Win32_LogicalDisk -Filter "DriveType=3" | Sort-Object DeviceID | Select-Object DeviceID, VolumeName, FileSystem, Size, FreeSpace)

$result = [PSCustomObject]@{
    OS = $os
    CS = $cs
    CPUs = $cpus
    GPUs = $gpus
    RamModules = $ramModules
    RamArray = $ramArray
    Board = $board
    Bios = [PSCustomObject]@{
        Manufacturer = if ($bios) { $bios.Manufacturer } else { $null }
        Version = if ($bios) { $bios.SMBIOSBIOSVersion } else { $null }
        ReleaseDate = $biosDate
    }
    Disks = $disks
    Volumes = $volumes
}

$result | ConvertTo-Json -Depth 5 -Compress
"""

    creationflags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
    proc = subprocess.run(
        ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", ps_script],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        creationflags=creationflags,
        timeout=25,
    )
    if proc.returncode != 0:
        raise RuntimeError((proc.stderr or proc.stdout or "Ошибка PowerShell").strip())

    raw_out = proc.stdout.strip()
    if not raw_out:
        raise RuntimeError("Не удалось получить данные от WMI/CIM.")
    raw = json.loads(raw_out)

    os_info = raw.get("OS") or {}
    cs_info = raw.get("CS") or {}
    pc_name = _clean_str(cs_info.get("Name"), platform.node() or "ПК")
    os_caption = _clean_str(os_info.get("Caption"), "Windows")
    os_build = _clean_str(os_info.get("BuildNumber"), "")
    os_arch = _clean_str(os_info.get("OSArchitecture"), "")
    os_parts = [pc_name, os_caption]
    if os_build:
        os_parts.append(f"сборка {os_build}")
    if os_arch:
        os_parts.append(os_arch)
    os_summary = " • ".join(os_parts)

    # 1. Процессор
    cpus = raw.get("CPUs") or []
    cpu_rows: list[tuple[str, str]] = []
    for idx, cpu in enumerate(cpus):
        prefix = f"Процессор #{idx + 1} — " if len(cpus) > 1 else ""
        name = _clean_str(cpu.get("Name"))
        mfg = _clean_str(cpu.get("Manufacturer"))
        socket = _clean_str(cpu.get("SocketDesignation"))
        cores = cpu.get("NumberOfCores")
        threads = cpu.get("NumberOfLogicalProcessors")
        max_mhz = cpu.get("MaxClockSpeed")
        l2_kb = cpu.get("L2CacheSize")
        l3_kb = cpu.get("L3CacheSize")

        cpu_rows.append((f"{prefix}Модель", name))
        cpu_rows.append((f"{prefix}Производитель", mfg))
        if socket != "Не указано":
            cpu_rows.append((f"{prefix}Сокет", socket))
        if cores is not None and threads is not None:
            cpu_rows.append((f"{prefix}Ядра / Потоки", f"{cores} ядер / {threads} потоков"))
        if max_mhz:
            cpu_rows.append((f"{prefix}Базовая частота", f"{max_mhz / 1000:.2f} ГГц ({max_mhz} МГц)"))
        cache_parts = []
        if l2_kb:
            cache_parts.append(f"L2: {l2_kb / 1024:.1f} МБ" if l2_kb >= 1024 else f"L2: {l2_kb} КБ")
        if l3_kb:
            cache_parts.append(f"L3: {l3_kb / 1024:.0f} МБ" if l3_kb >= 1024 else f"L3: {l3_kb} КБ")
        if cache_parts:
            cpu_rows.append((f"{prefix}Кэш-память", " / ".join(cache_parts)))

    if not cpu_rows:
        cpu_rows.append(("Модель", "Не удалось определить"))

    # 2. Видеокарта
    gpus_raw = raw.get("GPUs") or []
    gpu_groups: list[list[tuple[str, str]]] = []
    for gpu in gpus_raw:
        rows: list[tuple[str, str]] = []
        rows.append(("Модель", _clean_str(gpu.get("Name"))))
        rows.append(("Производитель", _clean_str(gpu.get("AdapterCompatibility"))))
        vram = gpu.get("VramBytes")
        rows.append(("Видеопамять (VRAM)", _format_bytes_binary(vram)))
        drv = _clean_str(gpu.get("DriverVersion"))
        if drv != "Не указано":
            rows.append(("Версия драйвера", drv))
        rx, ry, hz = gpu.get("ResX"), gpu.get("ResY"), gpu.get("RefreshRate")
        if rx and ry:
            res_str = f"{rx} × {ry}"
            if hz:
                res_str += f" ({hz} Гц)"
            rows.append(("Текущее разрешение", res_str))
        gpu_groups.append(rows)

    if not gpu_groups:
        gpu_groups.append([("Модель", "Видеоадаптер не обнаружен")])

    # 3. Оперативная память
    ram_modules_raw = raw.get("RamModules") or []
    ram_array = raw.get("RamArray") or {}
    total_slots = ram_array.get("MemoryDevices")
    used_slots = len(ram_modules_raw)

    live_mem = _get_live_memory_status()
    sum_modules_bytes = sum(int(m.get("Capacity") or 0) for m in ram_modules_raw)
    total_phys = (live_mem[0] if live_mem else None) or cs_info.get("TotalPhysicalMemory") or sum_modules_bytes

    ram_summary: list[tuple[str, str]] = []
    if sum_modules_bytes:
        ram_summary.append(("Установленный объём", _format_bytes_binary(sum_modules_bytes)))
    else:
        ram_summary.append(("Установленный объём", _format_bytes_binary(total_phys)))

    if live_mem:
        avail = live_mem[1]
        used = max(0, live_mem[0] - avail)
        ram_summary.append(("Используется / Доступно", f"{_format_bytes_binary(used)} / {_format_bytes_binary(avail)}"))

    if total_slots:
        ram_summary.append(("Занято слотов", f"{used_slots} из {total_slots}"))
    elif used_slots:
        ram_summary.append(("Количество модулей", str(used_slots)))

    ram_modules_groups: list[list[tuple[str, str]]] = []
    for m in ram_modules_raw:
        m_rows: list[tuple[str, str]] = []
        locator = _clean_str(m.get("DeviceLocator"), "")
        mfg = _clean_str(m.get("Manufacturer"))
        part = _clean_str(m.get("PartNumber"))
        cap = m.get("Capacity")
        speed = m.get("ConfiguredClockSpeed") or m.get("Speed")
        mem_type = _map_memory_type(m.get("SMBIOSMemoryType"), m.get("MemoryType"))
        form_factor = _map_form_factor(m.get("FormFactor"))

        if locator:
            m_rows.append(("Слот", locator))
        m_rows.append(("Производитель", mfg))
        if part != "Не указано":
            m_rows.append(("Модель (Part Number)", part))
        m_rows.append(("Объём", _format_bytes_binary(cap)))
        type_str = mem_type if form_factor == "Не указан" else f"{mem_type} ({form_factor})"
        m_rows.append(("Тип / Форм-фактор", type_str))
        if speed:
            m_rows.append(("Частота", f"{speed} МГц"))
        ram_modules_groups.append(m_rows)

    # 4. Материнская плата
    board = raw.get("Board") or {}
    bios = raw.get("Bios") or {}
    board_rows: list[tuple[str, str]] = [
        ("Производитель", _clean_str(board.get("Manufacturer"))),
        ("Модель", _clean_str(board.get("Product"))),
    ]
    board_ver = _clean_str(board.get("Version"), "")
    if board_ver:
        board_rows.append(("Ревизия / Версия", board_ver))
    bios_ver = _clean_str(bios.get("Version"), "")
    bios_mfg = _clean_str(bios.get("Manufacturer"), "")
    bios_date = _clean_str(bios.get("ReleaseDate"), "")
    if bios_ver or bios_mfg:
        bios_text = " ".join(x for x in (bios_mfg, bios_ver) if x)
        if bios_date:
            bios_text += f" (от {bios_date})"
        board_rows.append(("BIOS / UEFI", bios_text))

    # 5. Накопители памяти
    disks_raw = raw.get("Disks") or []
    phys_disks: list[list[tuple[str, str]]] = []
    for d in disks_raw:
        d_rows: list[tuple[str, str]] = []
        d_rows.append(("Модель", _clean_str(d.get("Model"))))
        d_rows.append(("Объём", _format_bytes_storage(d.get("Size"))))

        media_type = _clean_str(d.get("MediaType"), "")
        bus_type = _clean_str(d.get("BusType"), "")
        iface = _clean_str(d.get("InterfaceType"), "")

        if media_type and media_type.lower() != "unspecified":
            type_label = media_type
        else:
            type_label = _clean_str(d.get("WmiMediaType"), "Накопитель")
        bus_label = bus_type if bus_type else iface
        if bus_label and bus_label != "Не указано":
            d_rows.append(("Тип / Интерфейс", f"{type_label} ({bus_label})"))
        else:
            d_rows.append(("Тип", type_label))

        health = _clean_str(d.get("HealthStatus"), "") or _clean_str(d.get("Status"), "")
        if health:
            d_rows.append(("Состояние", health))
        phys_disks.append(d_rows)

    if not phys_disks:
        phys_disks.append([("Накопители", "Физические диски не обнаружены")])

    volumes_raw = raw.get("Volumes") or []
    logical_rows: list[tuple[str, str]] = []
    for v in volumes_raw:
        letter = _clean_str(v.get("DeviceID"), "?")
        vol_name = _clean_str(v.get("VolumeName"), "")
        fs = _clean_str(v.get("FileSystem"), "")
        size = v.get("Size")
        free = v.get("FreeSpace")
        left_title = f"Раздел {letter}" + (f" ({vol_name})" if vol_name else "")
        right_val = f"Свободно {_format_bytes_storage(free)} из {_format_bytes_storage(size)}"
        if fs:
            right_val += f" • {fs}"
        logical_rows.append((left_title, right_val))

    return {
        "os_summary": os_summary,
        "cpu": cpu_rows,
        "gpu": gpu_groups,
        "ram": {
            "summary": ram_summary,
            "modules": ram_modules_groups,
        },
        "motherboard": board_rows,
        "drives": {
            "physical": phys_disks,
            "logical": logical_rows,
        },
    }


class _HwCollectorWorker(QtCore.QObject):
    finished = QtCore.Signal(dict)
    failed = QtCore.Signal(str)

    @QtCore.Slot()
    def run(self):
        try:
            data = collect_system_info()
            self.finished.emit(data)
        except Exception as exc:
            self.failed.emit(str(exc))


class HwinInfoWidget(QtWidgets.QWidget):
    statusMessage = QtCore.Signal(str, int)

    def __init__(self, parent: QtWidgets.QWidget | None = None):
        super().__init__(parent)
        self.setObjectName("hwinfoPage")

        self.current_theme = "light"
        self._loaded = False
        self._is_loading = False
        self._last_data: dict | None = None
        self._thread: QtCore.QThread | None = None
        self._worker: _HwCollectorWorker | None = None
        self._section_headers: list[tuple[QtWidgets.QLabel, str]] = []

        self._setup_ui()
        self.apply_theme("light")

    def _setup_ui(self):
        self.rootLayout = QtWidgets.QVBoxLayout(self)
        self.rootLayout.setContentsMargins(24, 20, 24, 16)
        self.rootLayout.setSpacing(14)

        # Верхняя шапка HWIN INFO
        self.headerCard = QtWidgets.QFrame(self)
        self.headerCard.setObjectName("hwHeaderCard")
        headerLayout = QtWidgets.QHBoxLayout(self.headerCard)
        headerLayout.setContentsMargins(20, 16, 20, 16)
        headerLayout.setSpacing(14)

        titleBlock = QtWidgets.QVBoxLayout()
        titleBlock.setSpacing(2)

        titleRow = QtWidgets.QHBoxLayout()
        titleRow.setSpacing(10)

        self.titleLabel = QtWidgets.QLabel("HWIN INFO", self.headerCard)
        self.titleLabel.setObjectName("hwTitleLabel")

        self.badgeLabel = QtWidgets.QLabel("SYS", self.headerCard)
        self.badgeLabel.setObjectName("hwBadge")
        self.badgeLabel.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.badgeLabel.setFixedHeight(28)

        titleRow.addWidget(self.titleLabel)
        titleRow.addWidget(self.badgeLabel)
        titleRow.addStretch()

        self.subtitleLabel = QtWidgets.QLabel(
            "Сведения об аппаратном обеспечении компьютера",
            self.headerCard,
        )
        self.subtitleLabel.setObjectName("hwSubtitleLabel")

        titleBlock.addLayout(titleRow)
        titleBlock.addWidget(self.subtitleLabel)

        self.copyBtn = QtWidgets.QPushButton("Копировать отчёт", self.headerCard)
        self.copyBtn.setObjectName("hwCopyBtn")
        self.copyBtn.setCursor(QtGui.QCursor(QtCore.Qt.CursorShape.PointingHandCursor))
        self.copyBtn.setEnabled(False)
        self.copyBtn.clicked.connect(self.copy_report)

        self.refreshBtn = QtWidgets.QPushButton(" Обновить", self.headerCard)
        self.refreshBtn.setObjectName("hwRefreshBtn")
        self.refreshBtn.setCursor(QtGui.QCursor(QtCore.Qt.CursorShape.PointingHandCursor))
        self.refreshBtn.setIconSize(QtCore.QSize(16, 16))
        self.refreshBtn.clicked.connect(self.refresh_info)

        headerLayout.addLayout(titleBlock, stretch=1)
        headerLayout.addWidget(self.copyBtn, alignment=QtCore.Qt.AlignmentFlag.AlignVCenter)
        headerLayout.addWidget(self.refreshBtn, alignment=QtCore.Qt.AlignmentFlag.AlignVCenter)
        self.rootLayout.addWidget(self.headerCard)

        # Прокручиваемая область с карточками компонентов
        self.scrollArea = QtWidgets.QScrollArea(self)
        self.scrollArea.setObjectName("hwScrollArea")
        self.scrollArea.setWidgetResizable(True)
        self.scrollArea.setFrameShape(QtWidgets.QFrame.Shape.NoFrame)

        self.scrollContent = QtWidgets.QWidget()
        self.scrollContent.setObjectName("hwScrollContent")
        self.cardsLayout = QtWidgets.QVBoxLayout(self.scrollContent)
        self.cardsLayout.setContentsMargins(0, 0, 4, 0)
        self.cardsLayout.setSpacing(12)
        self.cardsLayout.addStretch()

        self.scrollArea.setWidget(self.scrollContent)
        self.rootLayout.addWidget(self.scrollArea, stretch=1)

    def apply_theme(self, theme_name: str):
        self.current_theme = theme_name if theme_name in THEMES else "light"
        palette = THEMES[self.current_theme]
        self.setStyleSheet(build_hwinfo_stylesheet(self.current_theme))
        self.refreshBtn.setIcon(create_hw_icon("refresh", palette["accent"], size=16))
        for icon_label, kind in self._section_headers:
            icon_label.setPixmap(create_hw_icon(kind, palette["accent"], size=20).pixmap(20, 20))

    def ensure_loaded(self):
        if not self._loaded and not self._is_loading:
            self.refresh_info()

    @QtCore.Slot()
    def refresh_info(self):
        if self._is_loading:
            return

        self._is_loading = True
        self.refreshBtn.setEnabled(False)
        self.copyBtn.setEnabled(False)
        self.subtitleLabel.setText("Сканирование оборудования компьютера...")
        self.statusMessage.emit("Сбор информации о компьютере...", 0)
        self._show_placeholder_card("Сбор данных о системе...", "Пожалуйста, подождите 1–2 секунды.")

        self._thread = QtCore.QThread(self)
        self._worker = _HwCollectorWorker()
        self._worker.moveToThread(self._thread)

        self._thread.started.connect(self._worker.run)
        self._worker.finished.connect(self._on_data_ready)
        self._worker.failed.connect(self._on_data_error)
        self._worker.finished.connect(self._thread.quit)
        self._worker.failed.connect(self._thread.quit)
        self._thread.finished.connect(self._cleanup_thread)

        self._thread.start()

    @QtCore.Slot()
    def _cleanup_thread(self):
        if self._worker is not None:
            self._worker.deleteLater()
            self._worker = None
        if self._thread is not None:
            self._thread.deleteLater()
            self._thread = None

    @QtCore.Slot(dict)
    def _on_data_ready(self, data: dict):
        self._is_loading = False
        self._loaded = True
        self._last_data = data
        self.refreshBtn.setEnabled(True)
        self.copyBtn.setEnabled(True)
        self.subtitleLabel.setText(data.get("os_summary", "Информация о системе"))
        self._render_data(data)
        self.statusMessage.emit("Информация о компьютере обновлена", 3000)

    @QtCore.Slot(str)
    def _on_data_error(self, message: str):
        self._is_loading = False
        self.refreshBtn.setEnabled(True)
        self.subtitleLabel.setText("Не удалось получить данные о компьютере")
        self._show_placeholder_card("Ошибка сбора данных", message)
        self.statusMessage.emit("Ошибка сбора информации о ПК", 4000)

    def _clear_cards(self):
        self._section_headers.clear()
        while self.cardsLayout.count():
            item = self.cardsLayout.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.deleteLater()

    def _show_placeholder_card(self, title: str, message: str):
        self._clear_cards()
        card = self._create_section_card(title, "cpu", [("Состояние", message)])
        self.cardsLayout.addWidget(card)
        self.cardsLayout.addStretch()

    def _create_section_card(
        self,
        title: str,
        icon_kind: str,
        rows: list[tuple[str, str]] | None = None,
        groups: list[tuple[str, list[tuple[str, str]]]] | None = None,
    ) -> QtWidgets.QFrame:
        palette = THEMES[self.current_theme]
        card = QtWidgets.QFrame(self.scrollContent)
        card.setObjectName("hwSectionCard")

        layout = QtWidgets.QVBoxLayout(card)
        layout.setContentsMargins(20, 16, 20, 14)
        layout.setSpacing(8)

        # Заголовок элемента компьютера
        headLayout = QtWidgets.QHBoxLayout()
        headLayout.setSpacing(10)

        iconLabel = QtWidgets.QLabel(card)
        iconLabel.setFixedSize(20, 20)
        iconLabel.setPixmap(create_hw_icon(icon_kind, palette["accent"], size=20).pixmap(20, 20))
        self._section_headers.append((iconLabel, icon_kind))

        titleLabel = QtWidgets.QLabel(title, card)
        titleLabel.setObjectName("hwSectionTitle")

        headLayout.addWidget(iconLabel)
        headLayout.addWidget(titleLabel)
        headLayout.addStretch()
        layout.addLayout(headLayout)

        # Характеристики: слева название, справа значение
        def add_rows(items: list[tuple[str, str]]):
            for idx, (key, val) in enumerate(items):
                rowFrame = QtWidgets.QFrame(card)
                rowFrame.setObjectName("hwRowLast" if idx == len(items) - 1 else "hwRow")
                rowLayout = QtWidgets.QHBoxLayout(rowFrame)
                rowLayout.setContentsMargins(2, 7, 2, 7)
                rowLayout.setSpacing(16)

                keyLabel = QtWidgets.QLabel(key, rowFrame)
                keyLabel.setObjectName("hwKeyLabel")
                keyLabel.setAlignment(QtCore.Qt.AlignmentFlag.AlignLeft | QtCore.Qt.AlignmentFlag.AlignVCenter)

                valLabel = QtWidgets.QLabel(val, rowFrame)
                valLabel.setObjectName("hwValLabel")
                valLabel.setAlignment(QtCore.Qt.AlignmentFlag.AlignRight | QtCore.Qt.AlignmentFlag.AlignVCenter)
                valLabel.setWordWrap(True)
                valLabel.setTextInteractionFlags(QtCore.Qt.TextInteractionFlag.TextSelectableByMouse)

                rowLayout.addWidget(keyLabel, stretch=1)
                rowLayout.addWidget(valLabel, stretch=2)
                layout.addWidget(rowFrame)

        if rows:
            add_rows(rows)

        if groups:
            for sub_title, sub_rows in groups:
                if sub_title:
                    subLabel = QtWidgets.QLabel(sub_title, card)
                    subLabel.setObjectName("hwSubgroupLabel")
                    layout.addWidget(subLabel)
                add_rows(sub_rows)

        return card

    def _render_data(self, data: dict):
        self._clear_cards()

        # 1. Процессор
        self.cardsLayout.addWidget(
            self._create_section_card("Процессор", "cpu", rows=data.get("cpu", []))
        )

        # 2. Видеокарта
        gpu_list = data.get("gpu", [])
        if len(gpu_list) <= 1:
            self.cardsLayout.addWidget(
                self._create_section_card("Видеокарта", "gpu", rows=gpu_list[0] if gpu_list else [])
            )
        else:
            gpu_groups = [(f"Видеоадаптер #{i + 1}", rows) for i, rows in enumerate(gpu_list)]
            self.cardsLayout.addWidget(
                self._create_section_card("Видеокарта", "gpu", groups=gpu_groups)
            )

        # 3. Оперативная память
        ram_data = data.get("ram", {})
        ram_groups: list[tuple[str, list[tuple[str, str]]]] = []
        if ram_data.get("summary"):
            ram_groups.append(("", ram_data["summary"]))
        for i, mod_rows in enumerate(ram_data.get("modules", [])):
            ram_groups.append((f"Модуль памяти #{i + 1}", mod_rows))
        self.cardsLayout.addWidget(
            self._create_section_card("Оперативная память", "ram", groups=ram_groups)
        )

        # 4. Материнская плата
        self.cardsLayout.addWidget(
            self._create_section_card("Материнская плата", "board", rows=data.get("motherboard", []))
        )

        # 5. Накопители памяти
        drives_data = data.get("drives", {})
        drive_groups: list[tuple[str, list[tuple[str, str]]]] = []
        phys = drives_data.get("physical", [])
        for i, d_rows in enumerate(phys):
            sub = f"Физический накопитель #{i + 1}" if len(phys) > 1 else "Физический накопитель"
            drive_groups.append((sub, d_rows))
        logical = drives_data.get("logical", [])
        if logical:
            drive_groups.append(("Логические разделы", logical))

        self.cardsLayout.addWidget(
            self._create_section_card("Накопители памяти", "drive", groups=drive_groups)
        )

        self.cardsLayout.addStretch()

    @QtCore.Slot()
    def copy_report(self):
        if not self._last_data:
            return

        lines: list[str] = [f"HWIN INFO — {self._last_data.get('os_summary', '')}", ""]

        def dump_section(title: str, rows: list[tuple[str, str]]):
            lines.append(f"[{title}]")
            for k, v in rows:
                lines.append(f"  {k}: {v}")
            lines.append("")

        dump_section("Процессор", self._last_data.get("cpu", []))

        for i, gpu_rows in enumerate(self._last_data.get("gpu", [])):
            t = f"Видеокарта #{i + 1}" if len(self._last_data.get("gpu", [])) > 1 else "Видеокарта"
            dump_section(t, gpu_rows)

        ram = self._last_data.get("ram", {})
        dump_section("Оперативная память", ram.get("summary", []))
        for i, mod in enumerate(ram.get("modules", [])):
            dump_section(f"Модуль ОЗУ #{i + 1}", mod)

        dump_section("Материнская плата", self._last_data.get("motherboard", []))

        drives = self._last_data.get("drives", {})
        for i, d_rows in enumerate(drives.get("physical", [])):
            dump_section(f"Накопитель #{i + 1}", d_rows)
        if drives.get("logical"):
            dump_section("Логические разделы", drives["logical"])

        QtWidgets.QApplication.clipboard().setText("\n".join(lines).strip())
        self.statusMessage.emit("Отчёт HWIN INFO скопирован в буфер обмена", 3000)