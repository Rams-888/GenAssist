from finder.resource_finder import ResourceFinder

finder = ResourceFinder()

apps = [
    "chrome",
    "spotify",
    "vlc",
    "discord",
    "steam",
    "notepad",
    "python"
]

for app in apps:

    print(f"\nSearching : {app}")

    print(finder.find(app))