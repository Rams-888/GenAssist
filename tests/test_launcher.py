from finder.resource_finder import ResourceFinder
from finder.launcher import Launcher


finder = ResourceFinder()
launcher = Launcher()

app = input("Enter application name : ")

path = finder.find(app)

print("\nFound :", path)

result = launcher.launch(path)

print(result)