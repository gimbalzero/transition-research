// Draws mermaid files as pictures.  NODE_PATH=$(npm root -g) node draw.js <mermaid.min.js> <out folder> <file.mmd> ...
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const [lib, out, ...files] = process.argv.slice(2); const b = await chromium.launch(); let bad = 0;
  for (const f of files) {
    const p = await b.newPage({ viewport: { width: 1500, height: 1000 }, deviceScaleFactor: 2 });
    const src = fs.readFileSync(f, 'utf8').replace(/&/g, '&amp;').replace(/</g, '&lt;');
    await p.setContent(`<body style="margin:20px;background:#fff"><pre class="mermaid">${src}</pre></body>`);
    await p.addScriptTag({ path: lib });
    try { await p.evaluate(async () => { mermaid.initialize({ startOnLoad: false }); await mermaid.run(); });
      const to = path.join(out, path.basename(f, '.mmd') + '.png'); await (await p.$('svg')).screenshot({ path: to }); console.log(to);
    } catch (e) { console.log(f, 'does not draw:', e.message); bad = 1; }
  }
  await b.close(); process.exit(bad);
})();
