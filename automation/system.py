import os
import subprocess


def shutdown():

    os.system("shutdown /s /t 5")

    return True


def restart():

    os.system("shutdown /r /t 5")

    return True


def lock():

    subprocess.run("rundll32.exe user32.dll,LockWorkStation")

    return True


def cancel_shutdown():

    os.system("shutdown /a")

    return True


def open_task_manager():

    subprocess.Popen("taskmgr.exe")

    return True


def open_control_panel():

    subprocess.Popen("control")

    return True


def open_settings():

    subprocess.Popen("start ms-settings:", shell=True)

    return True