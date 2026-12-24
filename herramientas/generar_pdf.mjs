// Convierte unidad-N/README.md en unidad-N/unidad-N.pdf. Usa el Chrome instalado.
// Uso: npm install && node generar_pdf.mjs 3
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import katex from 'katex';
import { marked } from 'marked';
import { chromium } from 'playwright-core';

const aqui = path.dirname(fileURLToPath(import.meta.url));
const modulo = (r) => pathToFileURL(path.join(aqui, 'node_modules', r)).href;

export function aHtml(archivo, { tema = 'light', abierto = false, extra = '' } = {}) {
  let md = fs.readFileSync(archivo, 'utf8').replace(/\r\n/g, '\n');
  const formulas = [];
  const guardar = (tex, displayMode) => {
    formulas.push(katex.renderToString(tex, { displayMode, throwOnError: true, strict: 'ignore' }));
    return `@@F${formulas.length - 1}@@`;
  };
  // GitHub no dibuja los bloques ```math dentro de <details>: las fórmulas grandes
  // van en línea con \displaystyle, centradas con un <div>.
  md = md.replace(/^<div align="center">\n\n\$`\\displaystyle (.+)`\$\n\n<\/div>$/gm, (_, t) => guardar(t, true))
    .replace(/\$`([^`]+)`\$/g, (_, t) => guardar(t, false));
  let html = marked.parse(md).replace(/@@F(\d+)@@/g, (_, i) => formulas[+i]);
  if (abierto) html = html.replace(/<details>/g, '<details open>');
  const base = pathToFileURL(path.dirname(path.resolve(archivo)) + path.sep).href;
  return `<!doctype html><html lang="es"><head><meta charset="utf-8"><base href="${base}">
<link rel="stylesheet" href="${modulo(`github-markdown-css/github-markdown-${tema}.css`)}">
<link rel="stylesheet" href="${modulo('katex/dist/katex.min.css')}">
<style>body{margin:0;background:${tema === 'dark' ? '#0d1117' : '#fff'}}${extra}</style></head>
<body><article class="markdown-body">${html}</article></body></html>`;
}

async function pdf(n) {
  const carpeta = path.join(aqui, '..', `unidad-${n}`);
  const temporal = path.join(carpeta, '.temporal.html');
  const extra = `.markdown-body{font-size:11.5px} summary{list-style:none;color:#1d4ed8;margin-bottom:6px} summary::marker{content:''}
    ul,ol{break-inside:avoid}
    details>:last-child,article>:last-child{margin-bottom:0 !important}
    h2,h3,h4,h3+p,h4+p:has(+table),p:has(+table),summary,p:has(+ p > .katex-display),p:has(+ p > img){break-after:avoid}
    p:has(> .katex-display){break-inside:avoid;padding-top:4px} .katex-display,img,table,blockquote{break-inside:avoid}
    .markdown-body img{display:block;margin:8px auto;max-height:95mm}
    .markdown-body .katex{font-size:1.12em} .markdown-body hr{height:1px}`;
  const aviso = '<p><em>Cálculo · Tecnicatura Universitaria en Inteligencia Artificial, UNAHUR. '
    + 'Material de un estudiante, no oficial, elaborado con asistencia de inteligencia artificial.</em></p>';
  const html = aHtml(path.join(carpeta, 'README.md'), { abierto: true, extra })
    .replace(/<p><a href="\.\.\/README\.md">[\s\S]*?<\/p>/g, '')
    .replace(' Intentá resolver cada ejercicio antes de abrir la solución.', '')
    .replaceAll('Ver solución', 'Solución')
    .replaceAll('href="../', 'href="https://github.com/javierpereyra-ciencias/calculo-unahur/blob/main/')
    .replace(/<hr>\s*<\/article>/, '</article>')
    .replace('</h1>', `</h1>${aviso}`)
    .replace('</head>', `<title>Cálculo · Unidad ${n} · Ejercicios resueltos</title></head>`);
  fs.writeFileSync(temporal, html);
  const navegador = await chromium.launch({ channel: 'chrome' });
  try {
    const p = await navegador.newPage();
    await p.goto(pathToFileURL(temporal).href, { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    await p.pdf({
      path: path.join(carpeta, `unidad-${n}.pdf`), format: 'A4', printBackground: true,
      margin: { top: '16mm', bottom: '16mm', left: '17mm', right: '17mm' }, displayHeaderFooter: true,
      headerTemplate: '<span></span>',
      footerTemplate: '<div style="font-size:8px;width:100%;text-align:center;color:#666"><span class="pageNumber"></span> / <span class="totalPages"></span></div>',
    });
  } finally {
    await navegador.close();
    fs.unlinkSync(temporal);
  }
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  await pdf(process.argv[2] ?? '3');
  console.log('PDF listo');
}
