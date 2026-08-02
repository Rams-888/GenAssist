from finder.application_finder import ApplicationFinder
from finder.file_finder import FileFinder
from finder.folder_finder import FolderFinder
from finder.shortcut_finder import ShortcutFinder


class ResourceFinder:

    def __init__(self):

        self.application = ApplicationFinder()

        self.file = FileFinder()

        self.folder = FolderFinder()

        self.shortcut = ShortcutFinder()

    def find(self, name):

        result = self.application.find(name)

        if result:
            return result

        result = self.shortcut.find(name)

        if result:
            return result

        result = self.file.find(name)

        if result:
            return result

        result = self.folder.find(name)

        if result:
            return result

        return None