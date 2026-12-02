/**
 * Скриншоты админки WordPress для отчёта по работам № 9–10.
 *
 * Использует установленный в системе браузер Edge (channel: 'msedge'),
 * поэтому не скачивает Chromium. Запуск:
 *   cd cms/tools
 *   npm install
 *   npm run shots
 */

import { chromium } from 'playwright-core';
import { mkdirSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const BASE = process.env.WP_URL ?? 'http://localhost:8080';
const USER = process.env.WP_ADMIN_USER ?? 'admin';
const PASS = process.env.WP_ADMIN_PASSWORD ?? 'Zdorovie2026!';

const shotsDir = resolve(dirname(fileURLToPath(import.meta.url)), '..', 'screenshots');
mkdirSync(shotsDir, { recursive: true });

const browser = await chromium.launch({ channel: 'msedge', headless: true });
const context = await browser.newContext({ viewport: { width: 1440, height: 1000 } });
const page = await context.newPage();

const shot = async (name) => {
	await page.waitForTimeout(700);
	await page.screenshot({ path: `${shotsDir}/${name}.png` });
	console.log(`✓ ${name}.png`);
};

await page.goto(`${BASE}/wp-login.php`, { waitUntil: 'domcontentloaded' });
await shot('admin-login');

await page.fill('#user_login', USER);
await page.fill('#user_pass', PASS);
await page.click('#wp-submit');
await page.waitForLoadState('domcontentloaded');
await page.waitForSelector('#wpadminbar', { timeout: 20000 });

await page.goto(`${BASE}/wp-admin/`, { waitUntil: 'domcontentloaded' });
await shot('admin-dashboard');

await page.goto(`${BASE}/wp-admin/edit.php?post_type=doctor`, { waitUntil: 'domcontentloaded' });
await shot('admin-doctors');

await page.goto(`${BASE}/wp-admin/post-new.php?post_type=doctor`, { waitUntil: 'domcontentloaded' });
await shot('admin-doctor-new');

await page.goto(`${BASE}/wp-admin/admin.php?page=zd-appointments`, { waitUntil: 'domcontentloaded' });
await shot('admin-appointments');

await browser.close();
console.log(`Готово: ${shotsDir}`);
