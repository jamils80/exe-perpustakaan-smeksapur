const { app, BrowserWindow, session, shell } = require('electron');
const path = require('path');

function createWindow() {
  // Otomatis izinkan akses kamera/webcam untuk pemindai QR Code di halaman web
  session.defaultSession.setPermissionRequestHandler((webContents, permission, callback) => {
    if (permission === 'media') {
      return callback(true);
    }
    callback(false);
  });

  const win = new BrowserWindow({
    width: 1200,
    height: 800,
    minWidth: 900,
    minHeight: 650,
    title: 'Perpustakaan QR - SMKN 1 Purwoasri',
    icon: path.join(__dirname, 'icon.ico'),
    autoHideMenuBar: true,
    webPreferences: {
      nodeIntegration: false,
      contextIsolation: true
    }
  });

  win.loadURL('https://jamils80.github.io/perputakan_qr/');

  win.webContents.setWindowOpenHandler(({ url }) => {
    if (!url.startsWith('https://jamils80.github.io/perputakan_qr')) {
      shell.openExternal(url);
      return { action: 'deny' };
    }
    return { action: 'allow' };
  });
}

app.whenReady().then(createWindow);

app.on('window-all-closed', () => {
  if (process.platform !== 'darwin') app.quit();
});
