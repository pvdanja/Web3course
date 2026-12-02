// Конвертация сохранённых JSON-отчётов Lighthouse в автономные HTML-страницы.
// Запуск: cd docs/lighthouse/tools && node convert.cjs

const fs = require('fs');
const path = require('path');
const { ReportGenerator } = require('lighthouse/report/generator/report-generator.js');

const base = path.resolve(__dirname, '..');
const names = ['before-desktop', 'after-desktop', 'before-mobile', 'after-mobile'];

for (const name of names) {
    const jsonPath = path.join(base, `${name}.json`);
    const json = JSON.parse(fs.readFileSync(jsonPath, 'utf8'));
    const html = ReportGenerator.generateReport(json, 'html');
    const htmlPath = path.join(base, `${name}.html`);
    fs.writeFileSync(htmlPath, html, 'utf8');
    console.log(`ok: ${name}.html (${(html.length / 1024).toFixed(0)} KB)`);
}
