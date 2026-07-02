from automation.applications import (
    open_browser,
    open_notepad,
    open_calculator,
    open_file_explorer,
    open_vs_code
)

from automation.browser import (
    search_google,
    search_youtube,
    search_github,
    search_stackoverflow
)

from automation.system import (
    shutdown,
    restart,
    lock,
    cancel_shutdown,
    open_task_manager,
    open_control_panel,
    open_settings
)

from automation.keyboard import *
from automation.mouse import *
from automation.files import *


def dispatch(command):

    intent = command.get("intent", "").upper()
    params = command.get("parameters", {})

    routes = {

        # ---------------- Applications ----------------

        "OPEN_BROWSER": lambda: open_browser(),
        "OPEN_NOTEPAD": lambda: open_notepad(),
        "OPEN_CALCULATOR": lambda: open_calculator(),
        "OPEN_FILE_EXPLORER": lambda: open_file_explorer(),
        "OPEN_VS_CODE": lambda: open_vs_code(),

        # ---------------- Browser ----------------

        "SEARCH_GOOGLE": lambda: search_google(params.get("query", "")),
        "SEARCH_YOUTUBE": lambda: search_youtube(params.get("query", "")),
        "SEARCH_GITHUB": lambda: search_github(params.get("query", "")),
        "SEARCH_STACKOVERFLOW": lambda: search_stackoverflow(params.get("query", "")),

        # ---------------- Keyboard ----------------

        "TYPE_TEXT": lambda: type_text(params.get("text", "")),
        "PRESS_ENTER": press_enter,
        "PRESS_TAB": press_tab,
        "PRESS_BACKSPACE": press_backspace,
        "PRESS_SPACE": press_space,
        "COPY": copy,
        "PASTE": paste,
        "CUT": cut,
        "UNDO": undo,
        "SAVE": save,
        "SELECT_ALL": select_all,

        "ARROW_UP": press_up,
        "ARROW_DOWN": press_down,
        "ARROW_LEFT": press_left,
        "ARROW_RIGHT": press_right,

        # ---------------- Mouse ----------------

        "MOUSE_LEFT": move_left,
        "MOUSE_RIGHT": move_right,
        "MOUSE_UP": move_up,
        "MOUSE_DOWN": move_down,
        "CLICK": click,
        "DOUBLE_CLICK": double_click,
        "SCROLL_UP": scroll_up,
        "SCROLL_DOWN": scroll_down,

        # ---------------- Files ----------------

        "CREATE_FOLDER": lambda: create_folder(params.get("folder_name", "")),
        "CREATE_TEXT_FILE": lambda: create_text_file(params.get("file_name", "")),
        "OPEN_DOWNLOADS": open_downloads,
        "OPEN_DOCUMENTS": open_documents,
        "OPEN_DESKTOP": open_desktop,

        # ---------------- System ----------------

        "SHUTDOWN": shutdown,
        "RESTART": restart,
        "LOCK": lock,
        "CANCEL_SHUTDOWN": cancel_shutdown,
        "OPEN_TASK_MANAGER": open_task_manager,
        "OPEN_CONTROL_PANEL": open_control_panel,
        "OPEN_SETTINGS": open_settings,
    }

    action = routes.get(intent)

    if action:
        action()
        return True

    print(f"Unknown intent: {intent}")
    return False