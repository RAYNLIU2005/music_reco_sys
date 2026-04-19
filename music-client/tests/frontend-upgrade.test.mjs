import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";

const projectRoot = path.resolve(import.meta.dirname, "..");
const packageJson = JSON.parse(fs.readFileSync(path.join(projectRoot, "package.json"), "utf8"));
const routerSource = fs.readFileSync(path.join(projectRoot, "src", "router", "index.ts"), "utf8");
const shimsSource = fs.readFileSync(path.join(projectRoot, "src", "shims-vue.d.ts"), "utf8");
const tsconfig = JSON.parse(fs.readFileSync(path.join(projectRoot, "tsconfig.json"), "utf8"));
const themeSource = fs.readFileSync(path.join(projectRoot, "src", "assets", "css", "var.scss"), "utf8");
const headerSource = fs.readFileSync(path.join(projectRoot, "src", "components", "layouts", "YinHeader.vue"), "utf8");
const homeSource = fs.readFileSync(path.join(projectRoot, "src", "views", "Home.vue"), "utf8");
const navSource = fs.readFileSync(path.join(projectRoot, "src", "enums", "nav.ts"), "utf8");

test("music-client uses current Vue 3 stack versions", () => {
  assert.equal(packageJson.dependencies.vue, "^3.5.32");
  assert.equal(packageJson.dependencies["vue-router"], "^4.6.4");
  assert.equal(packageJson.dependencies.vuex, "^4.1.0");
  assert.equal(packageJson.dependencies["element-plus"], "^2.13.7");
});

test("music-client keeps a Vue CLI 5 compatible TypeScript toolchain", () => {
  assert.equal(packageJson.devDependencies["@vue/cli-service"], "~5.0.9");
  assert.equal(packageJson.devDependencies["@vue/cli-plugin-typescript"], "~5.0.9");
  assert.equal(packageJson.devDependencies.typescript, "~4.9.5");
});

test("music-client augments runtime-core without replacing Vue exports", () => {
  assert.match(shimsSource, /declare module "@vue\/runtime-core"/);
  assert.match(shimsSource, /declare global\s*\{/);
  assert.match(shimsSource, /export \{\};/);
});

test("music-client includes declaration files in the TypeScript project", () => {
  assert.ok(tsconfig.include.includes("src/**/*.d.ts"));
  assert.ok(tsconfig.include.includes("tests/**/*.d.ts"));
});

test("music-client keeps core user routes intact", () => {
  const requiredRoutes = [
    'name: "home"',
    'name: "sign-in"',
    'name: "sign-up"',
    'name: "song"',
    'name: "song-sheet"',
    'name: "rank"',
    'name: "singer"',
    'name: "search"',
    'name: "setting"',
    'path: "/404"',
  ];

  for (const routeSnippet of requiredRoutes) {
    assert.match(routerSource, new RegExp(routeSnippet.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")));
  }
});

test("music-client keeps Vue CLI workflows available", () => {
  assert.equal(packageJson.scripts.serve, "vue-cli-service serve");
  assert.equal(packageJson.scripts.build, "vue-cli-service build");
  assert.equal(packageJson.scripts["type-check"], "vue-tsc --noEmit");
  assert.ok(packageJson.scripts["test:smoke"]);
});

test("music-client keeps the original theme variable surface", () => {
  assert.match(themeSource, /\$theme-background-color:/);
  assert.match(themeSource, /\$theme-header-color:/);
  assert.doesNotMatch(themeSource, /\$theme-accent-color:/);
});

test("music-client header keeps the classic search and user entry points", () => {
  assert.match(headerSource, /header-search/);
  assert.match(headerSource, /user-wrap/);
  assert.match(headerSource, /placeholder="搜索"/);
  assert.doesNotMatch(headerSource, /brand-copy/);
});

test("music-client home restores the original recommendation and login layout", () => {
  assert.match(homeSource, /play-list-container/);
  assert.match(homeSource, /content-rank-item/);
  assert.match(homeSource, /needLoging/);
  assert.match(homeSource, /PlaySingleList/);
  assert.match(homeSource, /SingerRankList/);
  assert.match(homeSource, /请先登录/);
  assert.doesNotMatch(homeSource, /hero-section/);
});

test("music-client keeps the original home navigation wording", () => {
  assert.match(navSource, /Home = "为你推荐"/);
});
