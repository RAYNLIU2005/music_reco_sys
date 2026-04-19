import fs from "node:fs/promises";
import path from "node:path";
import { chromium } from "playwright";

const rootDir = "E:/bs/music_reco_project";
const outputRoot = path.join(rootDir, "screen_inc");
const clientDir = path.join(outputRoot, "client");
const manageDir = path.join(outputRoot, "manage");

const clientBase = "http://127.0.0.1:8080";
const manageBase = "http://127.0.0.1:8081";

const clientPages = [
  { name: "home", path: "/" },
  { name: "sign_in", path: "/sign-in" },
  { name: "sign_up", path: "/sign-up" },
  { name: "song", path: "/song" },
  { name: "song_sheet", path: "/song-sheet" },
  { name: "rank", path: "/rank" },
  { name: "singer", path: "/singer" },
  { name: "search", path: "/search" },
  { name: "collect", path: "/collect" },
  { name: "interest", path: "/interest" },
  { name: "personal", path: "/personal" },
  { name: "personal_data", path: "/personal-data" },
  { name: "setting", path: "/setting" },
  { name: "lyric_1", path: "/lyric/1" },
  { name: "song_sheet_detail_1", path: "/song-sheet-detail/1" },
  { name: "singer_detail_1", path: "/singer-detail/1" },
  { name: "not_found", path: "/404" },
];

const managePages = [
  { name: "login", path: "/" },
  { name: "home", path: "/Home" },
  { name: "info", path: "/Info" },
  { name: "song", path: "/song" },
  { name: "singer", path: "/singer" },
  { name: "song_list", path: "/SongList" },
  { name: "list_song", path: "/ListSong" },
  { name: "comment", path: "/Comment" },
  { name: "consumer", path: "/Consumer" },
  { name: "collect", path: "/Collect" },
];

async function ensureDir(dir) {
  await fs.mkdir(dir, { recursive: true });
}

async function safeScreenshot(page, outputPath) {
  await page.screenshot({
    path: outputPath,
    fullPage: true,
    animations: "disabled",
  });
}

async function captureClient(browser) {
  const context = await browser.newContext({ viewport: { width: 1440, height: 1200 } });
  const page = await context.newPage();

  for (const item of clientPages) {
    await page.goto(new URL(item.path, clientBase).toString(), { waitUntil: "networkidle" });
    await page.screenshot({
      path: path.join(clientDir, `${item.name}.png`),
      fullPage: true,
      animations: "disabled",
    });
  }

  await context.close();
}

async function fillIfPresent(page, selectors, value) {
  for (const selector of selectors) {
    const element = page.locator(selector).first();
    if (await element.count()) {
      await element.fill(value);
      return true;
    }
  }
  return false;
}

async function clickIfPresent(page, selectors) {
  for (const selector of selectors) {
    const element = page.locator(selector).first();
    if (await element.count()) {
      await element.click();
      return true;
    }
  }
  return false;
}

async function captureManage(browser) {
  const context = await browser.newContext({ viewport: { width: 1440, height: 1200 } });
  const page = await context.newPage();

  await page.goto(manageBase, { waitUntil: "networkidle" });
  await safeScreenshot(page, path.join(manageDir, "login.png"));

  await fillIfPresent(page, ["input[placeholder='username']", "input[type='text']"], "admin");
  await fillIfPresent(page, ["input[placeholder='password']", "input[type='password']"], "123456");
  await clickIfPresent(page, ["button:has-text('登录')", "button:has-text('鐧诲綍')", ".login-btn"]);
  await page.waitForLoadState("networkidle");

  for (const item of managePages.slice(1)) {
    await page.goto(new URL(item.path, manageBase).toString(), { waitUntil: "networkidle" });
    await safeScreenshot(page, path.join(manageDir, `${item.name}.png`));
  }

  await context.close();
}

async function main() {
  await ensureDir(clientDir);
  await ensureDir(manageDir);

  const browser = await chromium.launch({ headless: true });
  try {
    await captureClient(browser);
    await captureManage(browser);
  } finally {
    await browser.close();
  }
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
