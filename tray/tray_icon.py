from pystray import Icon, Menu, MenuItem
from PIL import Image, ImageDraw


def create_image():

    print("Creating image...")

    image = Image.new("RGB", (64, 64), "blue")

    draw = ImageDraw.Draw(image)

    draw.rectangle((16, 16, 48, 48), fill="white")

    return image


def on_open(icon, item):

    print("Open clicked")


def on_exit(icon, item):

    print("Stopping tray...")

    icon.stop()


def show_tray():

    print("Starting tray...")

    image = create_image()

    icon = Icon(
        "GenAssist",
        image,
        "GenAssist",
        menu=Menu(
            MenuItem("Open", on_open),
            MenuItem("Exit", on_exit),
        ),
    )

    print("Running tray...")

    icon.run()

    print("Tray stopped.")