/* Contador de visitas (GoatCounter). Mis propios dispositivos se cuentan aparte, bajo la ruta /yo/...
   Para marcar un dispositivo como mío: abrir cualquier página del sitio con ?yo=1 (para quitar la marca: ?yo=0). */
(function () {
  var CODE = ''; // <-- código de GoatCounter (ej. 'camilo' si tu panel es camilo.goatcounter.com)
  if (!CODE) return;
  var h = location.hostname;
  if (h === 'localhost' || h === '127.0.0.1') return;
  try {
    var q = new URLSearchParams(location.search).get('yo');
    if (q === '1') localStorage.setItem('soy_camilo', '1');
    if (q === '0') localStorage.removeItem('soy_camilo');
  } catch (e) {}
  var mine = false;
  try { mine = localStorage.getItem('soy_camilo') === '1'; } catch (e) {}
  window.goatcounter = {
    endpoint: 'https://' + CODE + '.goatcounter.com/count',
    path: function (p) { return (mine ? '/yo' : '') + (p || location.pathname); }
  };
  var s = document.createElement('script');
  s.async = true;
  s.src = 'https://gc.zgo.at/count.js';
  document.head.appendChild(s);
  // Número visible en el pie: solo visitas de otras personas a la página principal
  var el = document.getElementById('visitas-n');
  if (el && !mine) {
    fetch('https://' + CODE + '.goatcounter.com/counter/' + encodeURIComponent('/') + '.json')
      .then(function (r) { return r.ok ? r.json() : null; })
      .then(function (d) { if (d && d.count) { el.textContent = d.count; el.parentNode.hidden = false; } })
      .catch(function () {});
  }
})();
