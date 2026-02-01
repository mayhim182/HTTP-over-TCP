import socket

class TCPServer:
    host = '127.0.0.1'
    port = 8888
    
    def __init__(self, host='127.0.0.1', port=8888):
        self.host = host
        self.port = port

    def start(self):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind((self.host, self.port))
        s.listen(5)

        print("Listening at", s.getsockname())

        while True:
            conn, addr = s.accept()
            print("Connected by", addr)

            data = conn.recv(1024)
            response = self.handle_request(data)
            conn.sendall(response)
            conn.close()

    def handle_request(self, data):
        """Handles incoming data and returns a response Override this subclass"""
        return data

class HTTPServer(TCPServer):
    def handle_request(self, data):
        response_line = b"HTTP/1.1 200 OK\r\n"
        
        headers = b"".join([
            b"Server: socket tcp \r\n",
            b"Content-Type: text/html\r\n"
        ])

        blank_line = b"\r\n"

        response_body = b"""<html>
            <head>HTTP OVER TCP</head>
            <body><h1>Request recieved!!</h1></body>
        </html>"""
        return b"".join([response_line, blank_line, response_body])
        #b is to convert string to bytes
        


if __name__ == '__main__':
    server = HTTPServer()
    server.start()


