const HOJA_ID = '1VJvjhLNata7EmuEXMLylK8JbIVFyHNMDR44IicfnuUQ';

function doPost(e) {
  const d = JSON.parse(e.postData.contents);
  const nombre = String(d.nombre || '').trim().slice(0, 40);
  const deseo = String(d.deseo || '').trim().slice(0, 1000);
  if (!nombre || !deseo) return responder(false);

  const lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try {
    const libro = SpreadsheetApp.openById(HOJA_ID);
    const hoja = libro.getSheetByName('Deseos') || libro.insertSheet('Deseos');
    if (hoja.getLastRow() === 0) hoja.appendRow(['ID', 'Nombre', 'Deseo', 'Fecha', 'Hora (Perú)']);
    const ahora = new Date();
    // Evita que un texto se ejecute como fórmula
    const limpio = s => /^[=+\-@]/.test(s) ? "'" + s : s;
    hoja.appendRow([Utilities.getUuid(), limpio(nombre), limpio(deseo),
      Utilities.formatDate(ahora, 'America/Lima', 'yyyy-MM-dd'),
      Utilities.formatDate(ahora, 'America/Lima', 'HH:mm:ss')]);
  } finally {
    lock.releaseLock();
  }
  return responder(true);
}

function responder(ok) {
  return ContentService.createTextOutput(JSON.stringify({ ok: ok }))
    .setMimeType(ContentService.MimeType.JSON);
}
