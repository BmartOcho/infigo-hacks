---
title: "Infigo REST API — authentication, rate limits, security"
source: "infigo-openapi"
url: "https://api.public.infigosoftware.rocks/"
type: "api-ref"
date: "2026-12-17"
tags: [api, auth, basic-auth, api-token, rate-limit, 429, security]
relevance: "high"
---

# Infigo API — authentication and rate limits

## Summary

Verbatim from the `Authorization` security scheme in the OpenAPI spec. Every endpoint requires it.

## Key takeaways

- Token is issued per storefront by Infigo support (Zendesk ticket).
- Basic auth: `Authorization: Basic base64(<token>:)` — token is the username, password empty.
- Base URL: `https://<storefront-host>/services/api` (the spec server is `https://infigo.platform.url.com/services/api` placeholder).
- Rate limit per token: default **50 requests / 10-second rolling window**; headers `X-RateLimit-Limit`, `X-RateLimit-Remaining`, `X-RateLimit-Reset`; 429 carries `Retry-After` (seconds).
- Pace ~1 request / 200 ms to stay under the default limit.

## Source text

### Overview

To ensure secure access to Infigo's API endpoints, an API Token is required for authentication. This document covers authentication, security best practices, and rate limiting guidelines.

---

### API Token Authentication

#### Requesting an API Token

1. **Create a Support Ticket**
   - Visit our Support Desk: https://infigosoftware.zendesk.com/hc/en-us/requests/new
   - Request a new API Token for your designated storefront

2. **Receive Your Token**
   - Our support team will generate and provide your unique API Token
   - Store this token securely - treat it like a password

#### Using the API Token

Our API uses **Basic Authentication** for secure access. The API Token serves as the username in the Basic Auth scheme.

##### Configuration

- **Authentication Type**: Basic Auth
- **Username**: Your API Token
- **Password**: Leave empty

##### Example Authorization Header

```
Authorization: Basic YTFiYTAwMjEtMTRiZi00YWNmLThkYTQtNzVmYTVjMDllMjdi
```

##### Using Postman

1. Download and install [Postman](https://infigosoftware.zendesk.com/hc/en-us/articles/360048785512)
2. Navigate to the **Authorization** tab
3. Select **Basic Auth** as the type
4. Paste your API Token into the **Username** field
5. Leave the **Password** field empty

---

### Rate Limiting

#### Overview

To ensure fair usage and maintain service quality for all users, our API implements rate limiting. This prevents individual clients from consuming excessive resources and helps maintain optimal performance.

#### Rate Limit Information

Rate limits are enforced **per API Token** using a 10-second rolling window and are typically set to:
- **Default**: 50 requests per 10-second window
- Custom limits may be configured based on your subscription or agreement

#### HTTP Headers

Every API response includes the following rate limit headers:

| Header | Description |
|--------|-------------|
| `X-RateLimit-Limit` | Maximum number of requests allowed per 10-second window |
| `X-RateLimit-Remaining` | Number of requests remaining in the current window |
| `X-RateLimit-Reset` | UTC timestamp when the rate limit window resets |
| `Retry-After` | Number of seconds to wait before retrying (only on 429 responses) |

##### Example Response Headers

```
X-RateLimit-Limit: 50
X-RateLimit-Remaining: 23
X-RateLimit-Reset: 2025-11-16T14:32:10Z
```

#### Handling Rate Limit Exceeded (HTTP 429)

When you exceed your rate limit, the API will return:
- **HTTP Status**: `429 Too Many Requests`
- **Response Body**: `Rate limit exceeded. Please try again later.`
- **Retry-After Header**: Indicates how many seconds to wait

##### Example 429 Response

```
HTTP/1.1 429 Too Many Requests
Content-Type: text/plain
X-RateLimit-Limit: 50
X-RateLimit-Remaining: 0
X-RateLimit-Reset: 2025-11-16T14:32:10Z
Retry-After: 8

Rate limit exceeded. Please try again later.
```

#### Best Practices for Rate Limiting

##### 1. Monitor Rate Limit Headers

Always check the `X-RateLimit-Remaining` header in your responses to track how many requests you have left.

```csharp
// Example: Check remaining requests
var remaining = response.Headers.GetValues("X-RateLimit-Remaining").FirstOrDefault();
if (int.Parse(remaining) < 10)
{
    // Approaching limit - slow down requests
}
```

##### 2. Implement Exponential Backoff

When you receive a 429 response, implement exponential backoff retry logic:

```csharp
int retryCount = 0;
int maxRetries = 3;
int baseDelay = 1000; // 1 second

while (retryCount < maxRetries)
{
    var response = await SendRequest();

    if (response.StatusCode == 429)
    {
        var retryAfter = response.Headers.GetValues("Retry-After").FirstOrDefault();
        var delay = int.Parse(retryAfter) * 1000; // Convert to milliseconds

        // Use exponential backoff if Retry-After not available
        if (delay == 0)
        {
            delay = baseDelay * (int)Math.Pow(2, retryCount);
        }

        await Task.Delay(delay);
        retryCount++;
        continue;
    }

    return response; // Success
}
```

##### 3. Cache Responses When Possible

Reduce API calls by caching responses that don't change frequently:
- Product catalogs
- Category listings
- Configuration data

##### 4. Batch Requests

Instead of making multiple individual requests, use batch endpoints when available:
- Use bulk operations for creating or updating multiple resources
- Combine related data requests where the API supports it

##### 5. Implement Request Queuing

For high-volume applications, implement a request queue to control the rate of outgoing requests:

```csharp
// Example: Simple rate limiter using SemaphoreSlim
private static SemaphoreSlim rateLimiter = new SemaphoreSlim(10, 10); // 10 concurrent requests
private static Timer resetTimer;

public async Task<HttpResponseMessage> MakeRateLimitedRequest(string url)
{
    await rateLimiter.WaitAsync();

    try
    {
        return await httpClient.GetAsync(url);
    }
    finally
    {
        // Release semaphore after a delay to maintain rate
        _ = Task.Delay(200).ContinueWith(_ => rateLimiter.Release()); // 50 requests/10 seconds = 200ms between requests
    }
}
```

##### 6. Spread Requests Over Time

Avoid burst traffic patterns:
- **Don't**: Send 50 requests at the start of each 10-second window
- **Do**: Distribute requests evenly throughout the 10-second window (approximately 1 request every 200ms)

##### 7. Handle 429 Responses Gracefully

Never ignore 429 responses. Always:
1. Log the rate limit event
2. Respect the `Retry-After` header
3. Notify relevant parties if consistently hitting limits
4. Consider requesting a higher rate limit if needed

#### Requesting Higher Rate Limits

If your application consistently requires more than the default rate limit:

1. **Contact Support**
   - Create a ticket at https://infigosoftware.zendesk.com/hc/en-us/requests/new
   - Provide details about your use case and expected request volume

2. **Provide Justification**
   - Explain why higher limits are needed
   - Describe the business value and use case
   - Demonstrate that you've implemented rate limiting best practices

3. **Review and Approval**
   - Our team will review your request
   - Higher limits may require a specific agreement or subscription tier

---

### Security Best Practices

#### 1. Protect Your API Token

- **Never** commit API tokens to version control
- Store tokens in environment variables or secure configuration systems
- Use secrets management tools (Azure Key Vault, AWS Secrets Manager, etc.)
- Rotate tokens periodically

#### 2. Use HTTPS Only

- **Always** use HTTPS endpoints
- Never send API tokens over unencrypted HTTP connections

#### 3. Implement Proper Error Handling

- Don't expose API tokens in error messages or logs
- Log authentication failures for security monitoring
- Implement proper exception handling for network errors

#### 4. Monitor API Usage

- Track API response times and error rates
- Set up alerts for unusual patterns or excessive 429 responses
- Review logs regularly for security anomalies

#### 5. Validate Responses

- Always validate API responses before processing
- Check HTTP status codes
- Verify response content types and structure

---

### Troubleshooting

#### Common Issues

| Issue | Cause | Solution |
|-------|-------|----------|
| 401 Unauthorized | Invalid or missing API token | Verify token is correct and included in Authorization header |
| 403 Forbidden | Token doesn't have required permissions | Contact support to verify token permissions |
| 429 Too Many Requests | Rate limit exceeded | Implement backoff strategy, reduce request frequency |
| 500 Internal Server Error | Server-side issue | Retry with exponential backoff, contact support if persistent |

#### Getting Help

If you encounter issues with authentication or rate limiting:

1. **Check Documentation**: Review this guide and API documentation
2. **Review Headers**: Examine request/response headers for diagnostic information
3. **Contact Support**: Create a ticket at https://infigosoftware.zendesk.com/hc/en-us/requests/new

Include in your support ticket:
- API Token (first/last 4 characters only)
- Timestamp of the issue
- Request details (endpoint, method, headers)
- Response status code and headers
- Any error messages received

---

### Additional Resources

- API Documentation: [Link to main API docs]
- Postman Guide: https://infigosoftware.zendesk.com/hc/en-us/articles/360048785512
- Support Desk: https://infigosoftware.zendesk.com/hc/en-us/requests/new

---

*Last Updated: November 2025*

## Related

- [[infigo-api-overview]]
