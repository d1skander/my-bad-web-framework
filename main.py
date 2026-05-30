import socket


from colorama import init as colorama_init
from colorama import Fore, Back, Style


colorama_init()


class Server:
    def __init__(self, port):
        self.server = socket.socket()
        self.hostname = socket.gethostbyname("localhost")
        self.port = port


    def run(self):
        self.server.bind((self.hostname, self.port))
        self.server.listen(10)
        print(Fore.LIGHTGREEN_EX, Back.WHITE, Style.BRIGHT + "Старт сервера")
        while True:
            con, addr = self.server.accept()
            print(con, addr)
            con.close()


if __name__ == "__main__":
    server = Server(port=5656)
    server.run()
