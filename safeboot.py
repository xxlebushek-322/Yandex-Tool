from __future__ import annotations

import argparse
import ctypes
import os
import re
import subprocess
import sys

GUID_RE = re.compile(
    r"\{[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\}"
)
TAG = "[SafeModeOnce]"
ELEVATED_FLAG = "--_elevated"


def is_admin() -> bool:
    try:
        return bool(ctypes.windll.shell32.IsUserAnAdmin())
    except Exception:
        return False


def relaunch_as_admin() -> bool:
    """Перезапускает скрипт с запросом повышения прав через UAC."""
    if getattr(sys, "frozen", False):
        executable = sys.executable
        args = [*sys.argv[1:], ELEVATED_FLAG]
    else:
        executable = sys.executable
        args = [os.path.abspath(__file__), *sys.argv[1:], ELEVATED_FLAG]

    params = subprocess.list2cmdline(args)
    shell32 = ctypes.windll.shell32
    shell32.ShellExecuteW.restype = ctypes.c_void_p
    ret = shell32.ShellExecuteW(
        None,
        "runas",
        executable,
        params,
        os.getcwd(),
        1,  # SW_SHOWNORMAL
    )
    ret_code = int(ret or 0)
    if ret_code <= 32:
        if ret_code == 5:
            print("Запрос прав администратора (UAC) отклонён пользователем.", file=sys.stderr)
        else:
            print(
                f"Не удалось перезапустить программу с правами администратора (код: {ret_code}).",
                file=sys.stderr,
            )
        return False
    return True


def get_safe_mode_state() -> int:
    """
    Возвращает режим загрузки Windows:
    0 — обычный режим
    1 — безопасный режим (minimal)
    2 — безопасный режим с поддержкой сети (network)
    """
    return ctypes.windll.user32.GetSystemMetrics(67)


def run_bcdedit(args: list[str]) -> str:
    result = subprocess.run(
        ["bcdedit", *args],
        capture_output=True,
        text=True,
        encoding="oem",
        errors="replace",
    )
    if result.returncode != 0:
        err = (result.stderr or result.stdout).strip()
        raise RuntimeError(f"Ошибка bcdedit ({' '.join(args)}): {err}")
    return result.stdout


def get_current_guid() -> str:
    out = run_bcdedit(["/enum", "{current}", "/v"])
    match = GUID_RE.search(out)
    if not match:
        raise RuntimeError("Не удалось определить GUID текущей записи загрузки.")
    return match.group(0)


def cleanup_old_entries(current_guid: str) -> int:
    """Удаляет оставшиеся от прошлых запусков временные записи [SafeModeOnce]."""
    out = run_bcdedit(["/enum", "OSLOADER", "/v"])
    blocks = re.split(r"\r?\n\s*\r?\n", out.strip())
    deleted = 0

    for block in blocks:
        if TAG in block:
            match = GUID_RE.search(block)
            if match:
                guid = match.group(0)
                if guid.lower() != current_guid.lower():
                    run_bcdedit(["/delete", guid])
                    deleted += 1

    return deleted


def schedule_one_time_safe_mode(mode: str) -> str:
    current_guid = get_current_guid()
    cleanup_old_entries(current_guid)

    desc = f"Safe Mode ({mode}) {TAG}"
    copy_out = run_bcdedit(["/copy", "{current}", "/d", desc])
    match = GUID_RE.search(copy_out)
    if not match:
        raise RuntimeError(
            f"Не удалось извлечь GUID созданной записи из ответа bcdedit:\n{copy_out}"
        )
    new_guid = match.group(0)

    try:
        run_bcdedit(["/set", new_guid, "safeboot", mode])
        run_bcdedit(["/bootsequence", new_guid])
    except Exception:
        subprocess.run(["bcdedit", "/delete", new_guid], capture_output=True)
        raise

    return new_guid


def cancel_scheduled_safe_mode() -> None:
    subprocess.run(
        ["bcdedit", "/deletevalue", "{bootmgr}", "bootsequence"],
        capture_output=True,
        text=True,
        encoding="oem",
        errors="replace",
    )
    current_guid = get_current_guid()
    deleted = cleanup_old_entries(current_guid)
    print(f"Однократный вход в безопасный режим отменён (удалено записей: {deleted}).")


def reboot_now() -> None:
    result = subprocess.run(
        ["shutdown", "/r", "/t", "0"],
        capture_output=True,
        text=True,
        encoding="oem",
        errors="replace",
    )
    if result.returncode != 0:
        err = (result.stderr or result.stdout).strip()
        raise RuntimeError(f"Не удалось перезагрузить ПК: {err}")


def choose_mode_interactive() -> str | None:
    print("Выберите режим однократной загрузки:")
    print("  1 — Обычный безопасный режим (minimal)")
    print("  2 — Безопасный режим с загрузкой сетевых драйверов (network)")
    print("  0 — Выход")

    choice = input("Ваш выбор [1]: ").strip() or "1"
    if choice == "1":
        return "minimal"
    if choice == "2":
        return "network"
    return None


def main() -> tuple[int, bool]:
    """Возвращает (код_выхода, нужна_ли_пауза_в_новом_окне)."""
    parser = argparse.ArgumentParser(
        description="Однократная перезагрузка Windows в безопасный режим без изменения основных параметров."
    )
    parser.add_argument(
        "-m",
        "--mode",
        choices=("minimal", "network"),
        help="Режим: minimal (обычный) или network (с сетью).",
    )
    parser.add_argument(
        "--no-reboot",
        action="store_true",
        help="Настроить однократный вход в безопасный режим, но не перезагружать ПК сразу.",
    )
    parser.add_argument(
        "-y",
        "--yes",
        action="store_true",
        help="Не запрашивать подтверждение перед перезагрузкой.",
    )
    parser.add_argument(
        "--cancel",
        action="store_true",
        help="Отменить запланированный вход в безопасный режим (если перезагрузка ещё не выполнялась).",
    )
    parser.add_argument(
        ELEVATED_FLAG,
        action="store_true",
        help=argparse.SUPPRESS,
    )
    args = parser.parse_args()

    parser.add_argument(
        ELEVATED_FLAG,
        action="store_true",
        help=argparse.SUPPRESS,
    )
    parser.add_argument(
        "--safeboot",
        action="store_true",
        help=argparse.SUPPRESS,
    )
    
    if sys.platform != "win32":
        print("Этот скрипт предназначен только для Windows.", file=sys.stderr)
        return 1, True

    if not is_admin():
        if getattr(args, "_elevated", False):
            print("Не удалось получить права администратора.", file=sys.stderr)
            return 1, True
        ok = relaunch_as_admin()
        return (0 if ok else 1), False

    if args.cancel:
        cancel_scheduled_safe_mode()
        return 0, True

    if get_safe_mode_state() != 0:
        print(
            "Система уже работает в безопасном режиме.\n"
            "При следующей обычной перезагрузке Windows загрузится в стандартном режиме."
        )
        return 0, True

    mode = args.mode
    if not mode:
        mode = choose_mode_interactive()
        if not mode:
            print("Отменено.")
            return 0, True

    if not args.no_reboot and not args.yes:
        ans = input(
            f"Настроить однократный вход в безопасный режим ({mode}) и перезагрузить ПК сейчас? [y/N]: "
        ).strip().lower()
        if ans not in ("y", "yes", "д", "да"):
            print("Отменено. Изменения в BCD не вносились.")
            return 0, True

    guid = schedule_one_time_safe_mode(mode)
    print(f"Однократный вход в безопасный режим ({mode}) настроен: {guid}")
    print("Основные параметры загрузки не изменены — следующая перезагрузка после него будет обычной.")

    if args.no_reboot:
        print("Перезагрузите компьютер (именно «Перезагрузка», а не «Завершение работы»), чтобы войти в безопасный режим.")
        print("Для отмены выполните скрипт с флагом --cancel.")
        return 0, True

    reboot_now()
    print("Инициирована перезагрузка компьютера...")
    return 0, False


if __name__ == "__main__":
    elevated_window = ELEVATED_FLAG in sys.argv[1:]
    exit_code = 0
    need_pause = elevated_window

    try:
        exit_code, need_pause = main()
    except Exception as exc:
        print(f"Ошибка: {exc}", file=sys.stderr)
        exit_code = 1
        need_pause = elevated_window
    finally:
        if elevated_window and need_pause:
            try:
                input("\nНажмите Enter для выхода...")
            except EOFError:
                pass

    raise SystemExit(exit_code)