from AlphaBot import AlphaBot
import time
alphabot = AlphaBot()
for i in range(4):
    alphabot.forward()
    time.sleep(1)
    alphabot.right()
    time.sleep(0.4)
alphabot.stop()