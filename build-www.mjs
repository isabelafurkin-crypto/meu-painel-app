// Gera a pasta www (usada pelo app Android) a partir de src/index.html,
// trocando arquivos da internet por cópias locais para o app funcionar offline.
import fs from 'node:fs';
const out = 'www';
fs.rmSync(out, { recursive: true, force: true });
fs.mkdirSync(`${out}/fonts`, { recursive: true });
fs.mkdirSync(`${out}/js`, { recursive: true });
let html = fs.readFileSync('src/index.html', 'utf8');

const faces = [400, 500, 600, 700].map(w => {
  const f = `poppins-latin-${w}-normal.woff2`;
  fs.copyFileSync(`node_modules/@fontsource/poppins/files/${f}`, `${out}/fonts/${f}`);
  return `@font-face{font-family:Poppins;font-style:normal;font-weight:${w};font-display:swap;src:url(fonts/${f}) format('woff2')}`;
}).join('\n');
html = html.replace(/<link rel="preconnect"[^>]*>\s*/, '')
  .replace(/<link href="https:\/\/fonts\.googleapis\.com[^>]*>/, `<style>${faces}</style>`);

fs.copyFileSync('node_modules/sortablejs/Sortable.min.js', `${out}/js/Sortable.min.js`);
html = html.replace(/<script src="https:\/\/cdnjs\.cloudflare\.com\/ajax\/libs\/Sortable\/[^"]+"><\/script>/, '<script src="js/Sortable.min.js"></script>');

// Margens do sistema (barra de status e de navegação) informadas pelo Capacitor
html = html.replace(/env\(safe-area-inset-(top|bottom|left|right)\)/g, 'var(--safe-area-inset-$1,env(safe-area-inset-$1,0px))');

if (/fonts\.googleapis|cdnjs\.cloudflare/.test(html)) throw new Error('Ainda há recursos externos no HTML');
fs.writeFileSync(`${out}/index.html`, html);
console.log('www pronto:', fs.readdirSync(out, { recursive: true }).join(', '));
