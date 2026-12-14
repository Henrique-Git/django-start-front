import { resolve } from "node:path";
import { defineConfig } from "vite";


export default defineConfig({
  base: "/static/",
  build: {
    manifest: "manifest.json",
    outDir: resolve("../project/project/static"),
    emptyOutDir: true,
    rollupOptions: {
      input: resolve("src/main.ts"),
    },
  },
  server: {
    host: "localhost",
    port: 5173,
    strictPort: true,
    origin: "http://localhost:5173",
  },
});
