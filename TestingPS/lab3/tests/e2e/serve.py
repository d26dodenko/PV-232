"""Запускает установленную витрину на свободном порту с отдельной базой для UI-теста."""

from wsgiref.simple_server import make_server

from django.core.management import call_command
from django.core.wsgi import get_wsgi_application

if __name__ == "__main__":
    application = get_wsgi_application()
    call_command("migrate", interactive=False, verbosity=0)
    with make_server("127.0.0.1", 0, application) as server:
        print(server.server_port, flush=True)
        server.serve_forever()
