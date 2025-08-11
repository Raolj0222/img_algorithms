import http.server
import socketserver

PORT = 8000
DIRECTORY = "path_to_your_images"  # 图片所在的文件夹

# 创建一个请求处理类
class MyHandler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        path = super().translate_path(path)
        return path

# 启动服务器
handler = MyHandler
httpd = socketserver.TCPServer(("", PORT), handler)
print(f"Serving at port {PORT}")
httpd.serve_forever()
