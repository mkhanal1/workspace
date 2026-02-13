/**
 * @license
 * Copyright 2025 Google LLC
 * SPDX-License-Identifier: Apache-2.0
 */

import path from 'node:path';
import * as fs from 'node:fs';
import { PROJECT_ROOT } from '../../utils/paths';

describe('paths utils', () => {
  describe('PROJECT_ROOT', () => {
    it('should resolve to the workspace root directory', () => {
      // The project root should contain package.json
      const extensionConfigPath = path.join(
        PROJECT_ROOT,
        'package.json',
      );
      expect(fs.existsSync(extensionConfigPath)).toBe(true);
    });
  });
});
