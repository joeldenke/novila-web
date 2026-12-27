// Draws the picture a shared link shows (Open Graph, 1200 x 630), one per language, into site/share.
//
//   python3 tools/site/build_site.py && node tools/site/share_image.js   (needs Playwright with Chromium)
//
// It uses the site's own fonts and one of the app's screens. Run it when that screen or the words change, and commit
// the result; the builder only copies it.
const fs = require("fs");
const path = require("path");
const { chromium } = require("playwright");

const site = path.resolve(__dirname, "../../site");
const data = (file, type) => `data:${type};base64,${fs.readFileSync(path.join(site, file)).toString("base64")}`;
const words = {
  en: { title: "Find out what works for you.", sub: "Sleep, training and food in one calm app.", note: "Free. No account. No ads." },
  sv: { title: "Ta reda på vad som fungerar för dig.", sub: "Sömn, träning och kost i en lugn app.", note: "Gratis. Inget konto. Ingen reklam." },
};

const page = (lang) => `<!doctype html><html lang="${lang}"><meta charset="utf-8"><style>
@font-face { font-family: B; src: url(${data("fonts/bricolage_grotesque_medium.woff2", "font/woff2")}); }
@font-face { font-family: H; src: url(${data("fonts/hanken_grotesk_regular.woff2", "font/woff2")}); }
* { margin: 0; box-sizing: border-box; }
body { width: 1200px; height: 630px; overflow: hidden; position: relative; color: #f4ecdc; font-family: H;
  background: radial-gradient(700px 520px at 78% 105%, rgba(238,150,84,.42), transparent 70%),
    radial-gradient(800px 500px at 20% -10%, rgba(74,132,120,.38), transparent 70%), #0b110f; }
.text { position: absolute; left: 80px; top: 0; height: 630px; width: 620px; display: flex; flex-direction: column;
  justify-content: center; }
.name { font: 40px B; margin-bottom: 28px; }
h1 { font: 72px/1.04 B; letter-spacing: -.02em; margin-bottom: 26px; }
.sub { font-size: 32px; line-height: 1.3; }
.note { font-size: 26px; margin-top: 18px; opacity: .8; }
.phone { position: absolute; right: 90px; top: 64px; width: 330px; padding: 9px; border-radius: 48px; background: #000;
  border: 2px solid #46504b; box-shadow: 0 30px 80px rgba(0,0,0,.6); }
.phone img { display: block; width: 100%; border-radius: 38px; }
</style><div class="text"><p class="name">Novila</p><h1>${words[lang].title}</h1><p class="sub">${words[lang].sub}</p>
<p class="note">${words[lang].note}</p></div>
<div class="phone"><img src="${data("screens/today.webp", "image/webp")}"></div></html>`;

(async () => {
  const browser = await chromium.launch();
  const tab = await browser.newPage({ viewport: { width: 1200, height: 630 } });
  fs.mkdirSync(path.join(site, "share"), { recursive: true });
  for (const lang of Object.keys(words)) {
    await tab.setContent(page(lang));
    await tab.evaluate(() => document.fonts.ready);
    await tab.screenshot({ path: path.join(site, "share", `${lang}.png`) });
  }
  await browser.close();
})();
