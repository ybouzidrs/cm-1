// Usage : node outils/pdf.js <dossier> <nom1> [<nom2> ...]
// Transforme <dossier>/<nom>.html en <dossier>/<nom>.pdf (A4), avec les polices Andika et Lilita One intégrées.
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const [dir, ...names] = process.argv.slice(2);
  const css = fs.readFileSync(path.join(__dirname, 'video', 'fonts.css'), 'utf8');
  const b = await chromium.launch(); const p = await b.newPage();
  await p.route(/fonts\.googleapis\.com/, r => r.fulfill({ contentType: 'text/css', body: css }));
  for (const n of names) {
    await p.goto('file://' + path.resolve(dir, n + '.html')); await p.evaluate(() => document.fonts.ready);
    await p.pdf({ path: path.resolve(dir, n + '.pdf'), format: 'A4', printBackground: true, preferCSSPageSize: true });
  }
  await b.close();
})();
