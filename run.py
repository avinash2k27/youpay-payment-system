import argparse
import threading
import webbrowser

import uvicorn


def main() -> None:
    """Start the YouPay FastAPI server and optionally open the checkout GUI."""
    parser = argparse.ArgumentParser(description="Run the YouPay server and GUI.")
    parser.add_argument("--host", default="127.0.0.1", help="Host to bind (default: 127.0.0.1)")
    parser.add_argument("--port", type=int, default=8080, help="Port to listen on (default: 8080)")
    parser.add_argument(
        "--no-browser",
        action="store_true",
        help="Do not automatically open the GUI in a browser",
    )
    args = parser.parse_args()

    url = f"http://localhost:{args.port}"
    print(f"Starting YouPay GUI at {url}")

    if not args.no_browser:
        threading.Timer(1.2, lambda: webbrowser.open(url)).start()

    uvicorn.run("app.main:app", host=args.host, port=args.port, reload=False)


if __name__ == "__main__":
    main()
