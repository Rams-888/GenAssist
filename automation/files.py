import os
import subprocess

# ---------- FOLDERS ----------

def create_folder(folder_name):

    try:
        os.makedirs(folder_name, exist_ok=True)
        print(f"Folder '{folder_name}' created.")
        return True

    except Exception as e:
        print(e)
        return False


def open_folder(path):

    try:
        subprocess.Popen(f'explorer "{path}"')
        return True

    except Exception as e:
        print(e)
        return False


# ---------- FILES ----------

def create_text_file(file_name):

    try:

        if not file_name.endswith(".txt"):
            file_name += ".txt"

        with open(file_name, "w") as f:
            f.write("")

        print(f"{file_name} created.")

        return True

    except Exception as e:

        print(e)

        return False


def delete_file(file_name):

    try:

        os.remove(file_name)

        print(f"{file_name} deleted.")

        return True

    except Exception as e:

        print(e)

        return False


def rename_file(old_name, new_name):

    try:

        os.rename(old_name, new_name)

        print("Renamed Successfully.")

        return True

    except Exception as e:

        print(e)

        return False


# ---------- COMMON WINDOWS FOLDERS ----------

def open_downloads():

    path = os.path.join(os.path.expanduser("~"), "Downloads")

    open_folder(path)


def open_documents():

    path = os.path.join(os.path.expanduser("~"), "Documents")

    open_folder(path)


def open_desktop():

    path = os.path.join(os.path.expanduser("~"), "Desktop")

    open_folder(path)