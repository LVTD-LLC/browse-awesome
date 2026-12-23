import { copyFile, mkdir } from "node:fs/promises";
import { dirname } from "node:path";

const vendorFiles = [
  {
    source: "node_modules/htmx.org/dist/htmx.min.js",
    destination: "frontend/static/vendors/js/htmx.min.js",
  },
  {
    source: "node_modules/alpinejs/dist/cdn.min.js",
    destination: "frontend/static/vendors/js/alpine.min.js",
  },
  {
    source: "node_modules/d3/dist/d3.min.js",
    destination: "frontend/static/vendors/js/d3.min.js",
  },
  {
    source: "node_modules/@fontsource-variable/geist/files/geist-latin-wght-normal.woff2",
    destination: "frontend/static/vendors/fonts/geist-latin-wght-normal.woff2",
  },
  {
    source: "node_modules/@fontsource-variable/geist-mono/files/geist-mono-latin-wght-normal.woff2",
    destination: "frontend/static/vendors/fonts/geist-mono-latin-wght-normal.woff2",
  },
];

for (const file of vendorFiles) {
  await mkdir(dirname(file.destination), { recursive: true });
  await copyFile(file.source, file.destination);
}
