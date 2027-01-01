// Writes the text from content.json into index.html, so search engines can read it without running the page.
// It uses the page's own markup(). Usage: node prerender.mjs index.html [output.html]
import { readFileSync, writeFileSync } from 'node:fs';

const [source, output = source] = process.argv.slice(2);
if (!source) throw new Error('Usage: node prerender.mjs index.html [output.html]');

const page = readFileSync(source, 'utf8');
const code = page.match(/const esc = [\s\S]*?(?=\/\/ markup ends)/)?.[0];
if (!code) throw new Error(`Found no markup() in ${source}`);
const markup = new Function(`${code}\nreturn markup;`)();
const { nav, main } = markup(JSON.parse(readFileSync(new URL('content.json', import.meta.url), 'utf8')));

const fill = (html, empty, inner) => {
  if (html.split(empty).length !== 2) throw new Error(`Expected exactly one ${empty} in ${source}`);
  return html.replace(empty, () => empty.replace('><', () => `>${inner}<`));
};
writeFileSync(output, fill(fill(page, '<nav aria-label="Sections"></nav>', nav), '<main id="main"></main>', main));
