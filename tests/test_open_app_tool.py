from tools.app.open_app import OpenApplicationTool


tool = OpenApplicationTool()

result = tool.execute("notepad.exe")

print(result)