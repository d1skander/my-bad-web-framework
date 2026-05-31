import socket
import requests


from colorama import init as colorama_init
from colorama import Fore, Back, Style

from jinja2 import Environment, select_autoescape, FileSystemLoader


colorama_init()


class Server:
    def __init__(self, hostname: str, port: int):
        self.server = socket.socket()
        self.hostname = socket.gethostbyname(hostname)
        self.port = port

    def route(self, path: str):
        def connect(func):
            route = (self.hostname, self.port)
            self.server.connect(route)
            self.server.send()
            data = self.server.recv(1024)
            print(f"Server sent: {data.decode()}")
            r = requests.get(f"https://{self.hostname}:{self.port}/{path}")
            self.server.close()
            return func(r)
        return connect

    def run(self, listen: int):
        self.server.bind((self.hostname, self.port))
        self.server.listen(listen)
        print(Fore.LIGHTGREEN_EX, Back.WHITE, Style.BRIGHT + "Старт сервера")
        print(Fore.LIGHTYELLOW_EX, Back.WHITE, Style.BRIGHT + f"https://{self.hostname}:{self.port}")
        while True:
            con, addr = self.server.accept()
            print(con, addr)
            con.close()


class Template:
    def __init__(self, route):
        self.env = Environment(
            loader=FileSystemLoader(route),
            autoescape=select_autoescape(["html"])
        )

    def page_template(self, name):
        return self.env.get_template(f"{name}.html")