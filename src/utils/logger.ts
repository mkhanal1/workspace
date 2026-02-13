/**
 * @license
 * Copyright 2025 Google LLC
 * SPDX-License-Identifier: Apache-2.0
 */

import * as fs from 'node:fs/promises';
import * as path from 'node:path';
import { PROJECT_ROOT } from './paths';

const logFilePath = path.join(PROJECT_ROOT, 'logs', 'server.log');

// Ensure the directory exists when the module is loaded.
(async () => {
  try {
    await fs.mkdir(path.dirname(logFilePath), { recursive: true });
  } catch (error) {
    // If we can't create the log directory, log to console as a fallback.
    // In CI environments or restrictive containers, this might fail.
    // We swallow the error to prevent crashing, as logging is secondary.
    if (process.env.NODE_ENV !== 'test') {
      console.error('Could not create log directory:', error);
    }
  }
})();

let isLoggingEnabled = false;

export function setLoggingEnabled(enabled: boolean) {
  isLoggingEnabled = enabled;
}

export function logToFile(message: string) {
  if (!isLoggingEnabled) {
    return;
  }
  const timestamp = new Date().toISOString();
  const logMessage = `${timestamp} - ${message}\n`;

  fs.appendFile(logFilePath, logMessage).catch((err) => {
    // Fallback to console if file logging fails
    console.error('Failed to write to log file:', err);
  });
}
