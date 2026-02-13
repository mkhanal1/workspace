/** @type {import('ts-jest').JestConfigWithTsJest} */
module.exports = {
  preset: 'ts-jest',
  testEnvironment: 'node',
  testMatch: ['**/*.test.ts', '**/*.spec.ts'],
  moduleFileExtensions: ['ts', 'js', 'json', 'node'],
  roots: ['<rootDir>/src'],
  transform: {
    '^.+\\.tsx?$': ['ts-jest', {
      tsconfig: 'tsconfig.json',
    }],
    // Transform marked and other ESM deps using ts-jest
    '^.+\\.m?js$': ['ts-jest', {
      useESM: true,
      isolatedModules: true,
    }],
  },
  transformIgnorePatterns: [
    'node_modules/(?!(marked|@exodus|html-encoding-sniffer|jsdom)/)',
  ],
};
