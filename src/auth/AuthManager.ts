/**
 * @license
 * Copyright 2025 Google LLC
 * SPDX-License-Identifier: Apache-2.0
 */

import { GoogleAuth } from 'google-auth-library';
// We use 'any' here to avoid tight coupling with specific auth client types
// that might differ between google-auth-library versions and googleapis.
// googleapis accepts the client returned by GoogleAuth.
export class AuthManager {
  private auth: GoogleAuth;

  constructor(scopes: string[]) {
    this.auth = new GoogleAuth({
      scopes: scopes,
    });
  }

  public async getAuthenticatedClient(): Promise<any> {
    return this.auth.getClient();
  }
}
