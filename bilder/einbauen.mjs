// Baut die selbst gezeichneten Bilder (bilder/kapitel-N/*.svg) in die Lerntrainer ein
// und kopiert danach den Lerntrainer in die Lehrerversion.
// Aufruf im Hauptordner:  node bilder/einbauen.mjs
import fs from 'node:fs';
// SVG als Text einbetten: braucht deutlich weniger Platz als base64
const alsAdresse = svg => { if (!svg.includes("'")) svg = svg.replace(/"/g, "'");
  return 'data:image/svg+xml;charset=utf-8,' + svg.replace(/[%#&"\n\r\t]/g, c => '%' + c.charCodeAt(0).toString(16).toUpperCase().padStart(2, '0')); };
for (const k of [1, 2, 3, 4, 6]) {
  const pfad = `natech-7/kapitel-${k}/lerntrainer.html`, ordner = `bilder/kapitel-${k}/`;
  const html = fs.readFileSync(pfad, 'utf8');
  const m = html.match(/const IMG = (\{.*?\});/);
  const img = JSON.parse(m[1]);
  const svgs = fs.existsSync(ordner) ? fs.readdirSync(ordner).filter(f => f.endsWith('.svg')).sort() : [];
  for (const f of svgs) img[f.slice(0, -4)] = alsAdresse(fs.readFileSync(ordner + f, 'utf8'));
  const rest = html.slice(0, m.index) + html.slice(m.index + m[0].length);
  // Bilder, die nirgends mehr vorkommen, werden weggelassen
  for (const n of Object.keys(img)) if (!new RegExp(`\\b${n}\\b`).test(rest)) delete img[n];
  const neu = html.slice(0, m.index) + 'const IMG = ' + JSON.stringify(img) + ';' + html.slice(m.index + m[0].length);
  fs.writeFileSync(pfad, neu);
  fs.writeFileSync(`lehrperson/${pfad}`, neu);
  const fremd = Object.keys(img).filter(n => !img[n].startsWith('data:image/svg') && !n.startsWith('ghs_'));
  console.log(`Kapitel ${k}: ${svgs.length} eigene Bilder, ${Math.round(neu.length / 1024)} KB` + (fremd.length ? `, noch alte Bilder: ${fremd.join(', ')}` : ''));
}
