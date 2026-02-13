const esbuild = require('esbuild');
const path = require('node:path');

async function build() {
  try {
    await esbuild.build({
      entryPoints: ['src/index.ts'],
      bundle: true,
      platform: 'node',
      target: 'node18',
      outfile: 'dist/index.js',
      minify: false, // Easier debugging if needed, can enable later
      sourcemap: true,
      external: ['jsdom'], // jsdom often has binary components or issues with bundling
      format: 'cjs',
      logLevel: 'info',
    });
    console.log('Build completed successfully!');
  } catch (error) {
    console.error('Build failed:', error);
    process.exit(1);
  }
}

build();
