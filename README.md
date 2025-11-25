# Multi-Client TCP Chat (Python)

Simple multi-client chat application using TCP sockets and threading.

## Files
- `server.py` - chat server. Run on a machine reachable by clients.
- `client.py` - console client. Connects to server and allows sending/receiving messages.
- `Untitled document.docx` - project report uploaded by user.

## Requirements
- Python 3.x

## Run
1. Start server:
```
python server.py
```
2. Start client(s) (in another terminal or machine):
```
python client.py
```
Enter a nickname when prompted.

## Notes
- Server uses port 55555 by default. Change `HOST`/`PORT` in the source if needed.
- This is a simple educational demo (no encryption, no persistence).

