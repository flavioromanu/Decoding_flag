from base64 import b64decode

def solve_level_1():
    # Il seguente messaggio è una stringa esadecimale. Decodificala per ottenere la flag.
    # 666c61677b68337834646563696d616c5f63346e5f62335f41424144424142457d
    flag = bytes.fromhex("666c61677b68337834646563696d616c5f63346e5f62335f41424144424142457d").decode() #decode leva b'...'
    print(flag)

def solve_level_2():
# Questa challenge è divisa in due parti. La prima parte è codificata in **base64**.
# La seconda parte è un numero intero (in base 10) che rappresenta dei byte in **big endian** — convertilo in `bytes` per
# ottenere il testo.
# Unisci le due parti per ottenere la flag completa.
    ciao = "ZmxhZ3t3NDF0XzF0c19hbGxfYjE="
    prima = b64decode(ciao).decode()
    seconda_flag=0x363436353635363436353635363436353635363
    #seconda = seconda.flag
    print(prima)

if __name__ == "__main__":
    solve_level_1()
    solve_level_2()

