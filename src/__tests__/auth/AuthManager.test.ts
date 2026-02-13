/**
 * @license
 * Copyright 2025 Google LLC
 * SPDX-License-Identifier: Apache-2.0
 */

import { AuthManager } from '../../auth/AuthManager';
import { GoogleAuth } from 'google-auth-library';

jest.mock('google-auth-library');

describe('AuthManager', () => {
  let authManager: AuthManager;
  const mockGetClient = jest.fn();

  beforeEach(() => {
    jest.clearAllMocks();
    (GoogleAuth as unknown as jest.Mock).mockImplementation(() => ({
      getClient: mockGetClient,
    }));
  });

  it('should initialize GoogleAuth with provided scopes', () => {
    const scopes = ['scope1', 'scope2'];
    authManager = new AuthManager(scopes);

    expect(GoogleAuth).toHaveBeenCalledWith({
      scopes: scopes,
    });
  });

  it('should return client from GoogleAuth', async () => {
    const scopes = ['scope1'];
    const mockClient = { id: 'mockClient' };
    mockGetClient.mockResolvedValue(mockClient);

    authManager = new AuthManager(scopes);
    const client = await authManager.getAuthenticatedClient();

    expect(mockGetClient).toHaveBeenCalled();
    expect(client).toBe(mockClient);
  });
});
