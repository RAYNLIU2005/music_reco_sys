import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";

const projectRoot = path.resolve(import.meta.dirname, "..");
const packageJson = JSON.parse(fs.readFileSync(path.join(projectRoot, "package.json"), "utf8"));
const distIndexPath = path.join(projectRoot, "dist", "index.html");
const distIndex = fs.readFileSync(distIndexPath, "utf8");

test("music-manage uses current Vue 3 stack versions", () => {
  assert.equal(packageJson.dependencies.vue, "^3.5.32");
  assert.equal(packageJson.dependencies["vue-router"], "^4.6.4");
  assert.equal(packageJson.dependencies.vuex, "^4.1.0");
  assert.equal(packageJson.dependencies["element-plus"], "^2.13.7");
});

test("music-manage keeps deployable dist assets", () => {
  assert.ok(fs.existsSync(distIndexPath));
  assert.match(distIndex, /<div id="app"><\/div>/);
  assert.match(distIndex, /chunk-vendors/);
  assert.match(distIndex, /app\./);
});

test("music-manage keeps Vue CLI workflows available", () => {
  assert.equal(packageJson.scripts.serve, "vue-cli-service serve");
  assert.equal(packageJson.scripts.build, "vue-cli-service build");
  assert.ok(packageJson.scripts["test:smoke"]);
});
