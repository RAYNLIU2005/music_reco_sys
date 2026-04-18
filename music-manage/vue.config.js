const { defineConfig } = require("@vue/cli-service");

const nodeHost = JSON.stringify(process.env.NODE_HOST || "http://localhost:8888");
const assetHost = JSON.stringify(
  process.env.NODE_ASSET_HOST || process.env.NODE_HOST || "http://localhost:8888"
);

module.exports = defineConfig({
  lintOnSave: false,
  transpileDependencies: true,
  chainWebpack: (config) => {
    config.plugin("define").tap((definitions) => {
      Object.assign(definitions[0]["process.env"], {
        NODE_HOST: nodeHost,
        NODE_ASSET_HOST: assetHost,
      });
      return definitions;
    });
  },
});
