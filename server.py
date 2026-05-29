from http.server import BaseHTTPRequestHandler, HTTPServer
import socket
import threading


HTTP_HOST = "0.0.0.0"
HTTP_PORT = 80

UDP_HOST = "0.0.0.0"
UDP_PORT = 4000

HTML = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Home Server Online</title>

  <style>
    * { box-sizing: border-box; }

    body {
      margin: 0;
      min-height: 100vh;
      font-family: Arial, Helvetica, sans-serif;
      background:
        radial-gradient(circle at top, #123456 0%, transparent 35%),
        linear-gradient(180deg, #020617, #0f172a);
      color: #e5e7eb;
      display: flex;
      align-items: center;
      justify-content: center;
      overflow: hidden;
    }

    .container {
      width: min(420px, 92vw);
      text-align: center;
      position: relative;
      padding: 40px 24px;
      border: 1px solid rgba(56, 189, 248, 0.25);
      border-radius: 28px;
      background: rgba(15, 23, 42, 0.72);
      box-shadow: 0 0 80px rgba(56, 189, 248, 0.18);
      backdrop-filter: blur(12px);
    }

    .flow {
      position: relative;
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 28px;
    }

    .node {
      width: 150px;
      padding: 18px 12px;
      border-radius: 22px;
      background: rgba(2, 6, 23, 0.9);
      border: 1px solid rgba(148, 163, 184, 0.25);
      box-shadow: inset 0 0 20px rgba(56, 189, 248, 0.05);
    }

    .icon {
      font-size: 42px;
      line-height: 1;
      margin-bottom: 8px;
    }

    .label {
      font-size: 14px;
      font-weight: bold;
      letter-spacing: 1.5px;
      color: #cbd5e1;
    }

    .line {
      width: 3px;
      height: 34px;
      background: linear-gradient(to bottom, #38bdf8, #22c55e);
      border-radius: 999px;
      opacity: 0.7;
    }

    .packet {
      position: absolute;
      top: 122px;
      left: 50%;
      width: 14px;
      height: 14px;
      transform: translateX(-50%);
      border-radius: 50%;
      background: #22c55e;
      box-shadow: 0 0 12px #22c55e, 0 0 28px #22c55e;
      animation: movePacket 3s linear infinite;
      z-index: -1;
    }

    @keyframes movePacket {
      0% { top: 122px; opacity: 0; }
      10% { opacity: 1; }
      90% { opacity: 1; }
      100% { top: 565px; opacity: 0; }
    }

    .status {
      margin-top: 34px;
      display: inline-flex;
      align-items: center;
      gap: 10px;
      padding: 12px 20px;
      border-radius: 999px;
      background: rgba(22, 101, 52, 0.25);
      color: #86efac;
      font-weight: bold;
      letter-spacing: 1px;
      border: 1px solid rgba(34, 197, 94, 0.4);
    }

    .dot {
      width: 12px;
      height: 12px;
      border-radius: 50%;
      background: #22c55e;
      box-shadow: 0 0 16px #22c55e;
      animation: pulse 1.4s infinite;
    }

    @keyframes pulse {
      0% { transform: scale(1); opacity: 1; }
      50% { transform: scale(1.45); opacity: 0.55; }
      100% { transform: scale(1); opacity: 1; }
    }

    .time {
      margin-top: 20px;
      color: #94a3b8;
      font-size: 14px;
    }

    .domain {
      margin-top: 8px;
      color: #64748b;
      font-size: 13px;
    }
  </style>
</head>

<body>
  <main class="container">
    <div class="flow">
      <div class="packet"></div>

      <div class="node">
        <div class="icon">🌎</div>
        <div class="label">INTERNET</div>
      </div>

      <div class="line"></div>

      <div class="node">
        <div class="icon">☁️</div>
        <div class="label">VPS</div>
      </div>

      <div class="line"></div>

      <div class="node">
        <div class="icon">🔒</div>
        <div class="label">WIREGUARD</div>
      </div>

      <div class="line"></div>

      <div class="node">
        <div class="icon">🏠</div>
        <div class="label">HOME SERVER</div>
      </div>
    </div>

    <div class="status">
      <span class="dot"></span>
      ONLINE
    </div>

    <div class="time" id="time"></div>
    <div class="domain">acesso via VPS + túnel WireGuard</div>
  </main>

  <script>
    function updateTime() {
      const now = new Date();

      document.getElementById("time").textContent =
        now.toLocaleString("pt-BR", {
          dateStyle: "short",
          timeStyle: "medium"
        });
    }

    updateTime();
    setInterval(updateTime, 1000);
  </script>
</body>
</html>
"""

class RequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        print("\n[HTTP] ==============================")
        print(f"[HTTP] Cliente: {self.client_address}")

        for header, value in self.headers.items():
            print(f"[HTTP] {header}: {value}")

        print("[HTTP] ==============================\n")

        body = HTML.encode("utf-8")

        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()

        self.wfile.write(body)

def run_http_server():
    server = HTTPServer((HTTP_HOST, HTTP_PORT), RequestHandler)
    print(f"[HTTP] Servidor escutando em {HTTP_HOST}:{HTTP_PORT}")
    server.serve_forever()

def run_udp_server():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind((UDP_HOST, UDP_PORT))

    print(f"[UDP] Servidor escutando em {UDP_HOST}:{UDP_PORT}")

    while True:
        data, addr = sock.recvfrom(1024)

        mensagem = data.decode(errors="replace")

        print(f"[UDP] Recebido de {addr}: {mensagem}")

        resposta = f"ECHO: {mensagem}"

        sock.sendto(resposta.encode(), addr)

if __name__ == "__main__":
    http_thread = threading.Thread(target=run_http_server)
    udp_thread = threading.Thread(target=run_udp_server)

    http_thread.start()
    udp_thread.start()

    http_thread.join()
    udp_thread.join()
