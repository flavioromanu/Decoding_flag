import base64

def solve_level_1():
    # Il seguente messaggio è una stringa esadecimale. Decodificala per ottenere la flag.
    # 666c61677b68337834646563696d616c5f63346e5f62335f41424144424142457d
    flag = bytes.fromhex("666c61677b68337834646563696d616c5f63346e5f62335f41424144424142457d").decode() #decode leva b'...'
    return flag

def solve_level_2() -> str:
    part1 = base64.b64decode("ZmxhZ3t3NDF0XzF0c19hbGxfYjE=")
    number = 664813035583918006462745898431981286737635929725
    size = (number.bit_length() + 7) // 8
    part2 = number.to_bytes(size, "big")
    return (part1 + part2).decode()



def solve_level_3() -> str:
    data = "NjY2YzYxNjc3YjZjMzQ3OTMzNzIzNTVmMzA2ZTVmNmMzNDc5MzM3MjM1N2Q="
    return bytes.fromhex(base64.b64decode(data).decode()).decode()



def solve_level_4() -> str:
    data = "Wm14aFozdGlOSE16WDNNeGVIUjVYMll3ZFhKZk1XNWpNM0IwTVRCdWZRPT0="
    return base64.b64decode(base64.b64decode(data)).decode()



def solve_level_5() -> str:
    data = "7d72337474346d5f73337479625f35647234776b6334627b67616c66"
    return bytes.fromhex(data)[::-1].decode()



def solve_level_6() -> str:
    data = "0066006c00610067007b007a003300720030005f00700034006400640031006e0067005f0033007600330072007900770068003300720033007d"
    return bytes.fromhex(data).decode("utf-16-be")



def solve_level_7() -> str:
    data = "4e6a5932597a59784e6a6333596a63304e6a67334d6a4d7a4d7a4d315a6a5a6a4d7a51334f544d7a4e7a49334d7a566d4e6a517a4d7a4d7a4e7a41335a413d3d"
    layer1 = bytes.fromhex(data).decode()
    layer2 = base64.b64decode(layer1).decode()
    return bytes.fromhex(layer2).decode()



def solve_level_8() -> str:
    parts = [
        "666c6167",
        "e20xeA==",
        "5f346e64",
        "X200dA==",
        "63685f33",
        "bmMwZA==",
        "316e6735",
        "fQ==",
    ]
    out = bytearray()
    for part in parts:
        try:
            out.extend(bytes.fromhex(part))
        except ValueError:
            out.extend(base64.b64decode(part))
    return out.decode()



def solve_level_9() -> str:
    data = "bXNobntqNDN6NHlfdDMzYXpfaTR6MzY0fQ=="
    encoded = base64.b64decode(data).decode()
    result = []
    for ch in encoded:
        if "a" <= ch <= "z":
            offset = (ord(ch) - ord("a") - 7) % 26
            result.append(chr(ord("a") + offset))
        else:
            result.append(ch)
    return "".join(result)



def solve_level_10() -> str:
    # Il dato fornito e' solo una stringa base64 che decodifica in 32 byte
    # apparentemente non testuali:
    #   a474a39d15b4945f625b60202235ee1e35f29cff239ad0699c32f9a369eb9502
    # Senza una chiave, una hint aggiuntiva o una trasformazione specificata,
    # la flag non e' ricostruibile in modo deterministico.
    return "UNSOLVED_LEVEL_10"



def main() -> None:
    solvers = [
        solve_level_1,
        solve_level_2,
        solve_level_3,
        solve_level_4,
        solve_level_5,
        solve_level_6,
        solve_level_7,
        solve_level_8,
        solve_level_9,
        solve_level_10,
    ]
    for index, solver in enumerate(solvers, start=1):
        print(f"Level {index}: {solver()}")


if __name__ == "__main__":
    main()


