"""Single running window: later launches (menu tasto destro, Invia a) forward their files.

The first process takes a lock file and listens on a local socket; any other
process that cannot take the lock sends its paths to that socket and exits.
"""
import json
import os
from pathlib import Path
from PyQt6.QtCore import QDir, QElapsedTimer, QLockFile, QObject, QThread, pyqtSignal
from PyQt6.QtNetwork import QLocalServer, QLocalSocket


def _name():
    user = os.environ.get('USERNAME') or os.environ.get('USER') or 'utente'
    safe = ''.join(c for c in user if c.isalnum())[:32] or 'utente'
    return 'ConvertitoreUniversale-' + safe


def files_from_arguments(arguments):
    """Keep only existing files or folders passed on the command line."""
    result = []
    for argument in arguments:
        if not argument or argument.startswith('-'):
            continue
        try:
            path = Path(argument).resolve()
        except (OSError, ValueError):
            continue
        if path.exists():
            result.append(str(path))
    return result


def send_to_primary(paths, name=None, timeout_ms=4000):
    """Deliver paths to an already open window. Returns True if one received them."""
    name = name or _name()
    payload = json.dumps({'files': list(paths)}).encode('utf-8')
    timer = QElapsedTimer()
    timer.start()
    while timer.elapsed() < timeout_ms:
        socket = QLocalSocket()
        socket.connectToServer(name)
        if socket.waitForConnected(300):
            socket.write(payload)
            socket.flush()
            socket.waitForBytesWritten(1000)
            socket.disconnectFromServer()
            return True
        QThread.msleep(100)
    return False


class SingleInstance(QObject):
    """Owns the lock while the main window is open and receives forwarded files."""
    files_received = pyqtSignal(list)

    def __init__(self, name=None, parent=None):
        super().__init__(parent)
        self.name = name or _name()
        self.lock = QLockFile(QDir.temp().absoluteFilePath(self.name + '.lock'))
        self.lock.setStaleLockTime(0)
        self.server = None

    def acquire(self):
        """True if this process is the primary window."""
        if not self.lock.tryLock(0):
            self.lock.removeStaleLockFile()
            if not self.lock.tryLock(0):
                return False
        QLocalServer.removeServer(self.name)
        self.server = QLocalServer(self)
        self.server.setSocketOptions(QLocalServer.SocketOption.UserAccessOption)
        self.server.newConnection.connect(self._accept)
        self.server.listen(self.name)
        return True

    def _accept(self):
        while self.server.hasPendingConnections():
            socket = self.server.nextPendingConnection()
            socket.readyRead.connect(lambda s=socket: self._read(s))
            socket.disconnected.connect(lambda s=socket: self._read(s, final=True))

    def _read(self, socket, final=False):
        data = bytes(socket.property('buffer') or b'') + bytes(socket.readAll())
        socket.setProperty('buffer', data)
        if not final:
            return
        try:
            files = json.loads(data.decode('utf-8')).get('files', [])
        except (ValueError, AttributeError):
            files = []
        socket.deleteLater()
        self.files_received.emit([f for f in files if isinstance(f, str)])

    def release(self):
        if self.server is not None:
            self.server.close()
        self.lock.unlock()
