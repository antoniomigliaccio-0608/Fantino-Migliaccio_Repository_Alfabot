from AlphaBot import AlphaBot
import time
alphabot = AlphaBot()
while(True):
    cmd = input("Comando:")

    if cmd=="avanti":
        alphabot.forward()
        time.sleep(1)
        alphabot.stop()

    elif cmd=="indietro":
        alphabot.backward()
        time.sleep(1)
        alphabot.stop()

    elif cmd=="destra":
        alphabot.right()
        time.sleep(1)
        alphabot.stop()

    elif cmd=="sinistra":
        alphabot.left()
        time.sleep(1)
        alphabot.stop()
    elif cmd=="esci":
        alphabot.stop()
        break
