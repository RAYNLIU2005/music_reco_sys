const fs = require("fs");
const path = require("path");

const distJsDir = path.resolve(__dirname, "..", "music-manage", "dist", "js");
const manageRoot = path.resolve(__dirname, "..", "music-manage");

function normalizeSourcePath(sourcePath) {
  const marker = "./src/";
  const index = sourcePath.indexOf(marker);
  if (index === -1) {
    return null;
  }

  const relativePath = sourcePath.slice(index + 2).split("?")[0];
  if (!relativePath) {
    return null;
  }
  return path.resolve(manageRoot, relativePath);
}

function ensureDirectory(filePath) {
  fs.mkdirSync(path.dirname(filePath), { recursive: true });
}

function restoreSources() {
  const mapFiles = fs
    .readdirSync(distJsDir)
    .filter((name) => name.endsWith(".map"))
    .map((name) => path.join(distJsDir, name));

  const restoredFiles = new Map();

  for (const mapFile of mapFiles) {
    const sourceMap = JSON.parse(fs.readFileSync(mapFile, "utf8"));
    const sources = sourceMap.sources || [];
    const contents = sourceMap.sourcesContent || [];

    sources.forEach((sourcePath, index) => {
      const targetPath = normalizeSourcePath(sourcePath);
      const content = contents[index];

      if (!targetPath || typeof content !== "string" || restoredFiles.has(targetPath)) {
        return;
      }

      ensureDirectory(targetPath);
      fs.writeFileSync(targetPath, content, "utf8");
      restoredFiles.set(targetPath, true);
    });
  }

  console.log(`restored ${restoredFiles.size} files`);
}

restoreSources();
