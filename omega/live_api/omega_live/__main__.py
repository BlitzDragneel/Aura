import os
import socket

import uvicorn

from .app import create_app


def main():
    host, port = os.environ.get("OMEGA_API_HOST", "127.0.0.1"), int(os.environ.get("OMEGA_API_PORT") or os.environ.get("PORT") or "8787")
    app = create_app()
    if host == "::" and not socket.has_dualstack_ipv6():
        host = "0.0.0.0"
    if host != "::":
        return uvicorn.run(app, host=host, port=port, log_level="info")
    s = socket.create_server(("::", port), family=socket.AF_INET6, dualstack_ipv6=True, backlog=256)   # Railway's private network: both kinds of address
    uvicorn.Server(uvicorn.Config(app, log_level="info")).run(sockets=[s])


if __name__ == "__main__":
    main()
