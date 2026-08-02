import time

from ui.splash import SplashScreen

splash = SplashScreen()

for i in range(101):

    splash.update_progress(i)

    time.sleep(0.02)

time.sleep(1)

splash.close()