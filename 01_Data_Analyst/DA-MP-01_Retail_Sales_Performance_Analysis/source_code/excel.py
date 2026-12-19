import ctypes
import subprocess
import time

import pythoncom
import win32gui
import win32process
from win32com.client import Dispatch


def start_excel():
    # Address only our new Microsoft Excel window, even when WPS owns the COM registration.
    exe = r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE"
    proc = subprocess.Popen([exe, "/x", "data/raw/sales_data.csv"], startupinfo=hidden_window())
    windows = []

    def find_sheet(handle, _):
        if win32gui.GetClassName(handle) == "EXCEL7":
            windows.append(handle)

    def find_main(handle, _):
        if win32process.GetWindowThreadProcessId(handle)[1] == proc.pid:
            win32gui.EnumChildWindows(handle, find_sheet, None)

    for _ in range(40):
        time.sleep(.5)
        win32gui.EnumWindows(find_main, None)
        if windows:
            ptr = ctypes.c_void_p()
            iid = bytes(pythoncom.IID_IDispatch)
            result = ctypes.windll.oleacc.AccessibleObjectFromWindow(
                ctypes.c_void_p(windows[0]), -16, iid, ctypes.byref(ptr))
            if result == 0:
                window = pythoncom.ObjectFromAddress(ptr.value, pythoncom.IID_IDispatch)
                app = Dispatch(window).Application
                app.Visible = False
                app.DisplayAlerts = False
                return app
    raise RuntimeError("Open Microsoft Excel once to finish setup, then retry.")


def hidden_window():
    info = subprocess.STARTUPINFO()
    info.dwFlags = subprocess.STARTF_USESHOWWINDOW
    return info


if __name__ == "__main__":
    app = start_excel()
    print(app.Version, app.Path)
    app.Quit()
