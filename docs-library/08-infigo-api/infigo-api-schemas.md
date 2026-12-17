---
title: "Infigo REST API — data schemas (components)"
source: "infigo-openapi"
url: "https://api.public.infigosoftware.rocks/"
type: "api-ref"
date: "2026-12-17"
tags: [api, openapi, schemas, models, dto]
relevance: "high"
---

# Infigo API — schemas

## Summary

All 218 component schemas from the Infigo public OpenAPI spec (build 20234). Each heading is the schema name, so `grep -n '^### SchemaName'` jumps straight to it.

## Key takeaways

- Property tables list type, required, nullable, and the spec's own description.
- Enums are listed inline in the Type column.

## Schemas

### Authorization

# Authentication and Security ## Overview To ensure secure access to Infigo's API endpoints, an API Token is required for authentication. This document covers authentication, security best practices, and rate limiting guidelines. --- ## API Token Authentication ### Requesting an API Token 1. **Create a Support Ticket** - Visit our Support Desk: https://infigosoftware.zendesk.com/hc/en-us/requests/new - Request a new API Token for your designated storefront 2. **Receive Your Token** - Our support team will generate and provide your unique API Token - Store this token securely - treat it like a password ### Using the API Token Our API uses **Basic Authentication** for secure access. The API Token serves as the username in the Basic Auth scheme. #### Configuration - **Authentication Type**: Basic Auth - **Username**: Your API Token - **Password**: Leave empty #### Example Authorization Header ``` Authorization: Basic YTFiYTAwMjEtMTRiZi00YWNmLThkYTQtNzVmYTVjMDllMjdi ``` #### Using Postman 1. Download and install [Postman](https://infigosoftware.zendesk.com/hc/en-us/articles/360048785512) 2. Navigate to the **Authorization** tab 3. Select **Basic Auth** as the type 4. Paste your API Token into the **Username** field 5. Leave the **Password** field empty --- ## Rate Limiting ### Overview To ensure fair usage and maintain service quality for all users, our API implements rate limiting. This prevents individual clients from consuming excessive resources and helps maintain optimal performance. ### Rate Limit Information Rate limits are enforced **per API Token** using a 10-second rolling window and are typically set to: - **Default**: 50 requests per 10-second window - Custom limits may be configured based on your subscription or agreement ### HTTP Headers Every API response includes the following rate limit headers: \| Header \| Description \| \|--------\|-------------\| \| `X-RateLimit-Limit` \| Maximum number of requests allowed per 10-second window \| \| `X-RateLimit-Remaining` \| Number of requests remaining in the current window \| \| `X-RateLimit-Reset` \| UTC timestamp when the rate limit window resets \| \| `Retry-After` \| Number of seconds to wait before retrying (only on 429 responses) \| #### Example Response Headers ``` X-RateLimit-Limit: 50 X-RateLimit-Remaining: 23 X-RateLimit-Reset: 2025-11-16T14:32:10Z ``` ### Handling Rate Limit Exceeded (HTTP 429) When you exceed your rate limit, the API will return: - **HTTP Status**: `429 Too Many Requests` - **Response Body**: `Rate limit exceeded. Please try again later.` - **Retry-After Header**: Indicates how many seconds to wait #### Example 429 Response ``` HTTP/1.1 429 Too Many Requests Content-Type: text/plain X-RateLimit-Limit: 50 X-RateLimit-Remaining: 0 X-RateLimit-Reset: 2025-11-16T14:32:10Z Retry-After: 8 Rate limit exceeded. Please try again later. ``` ### Best Practices for Rate Limiting #### 1. Monitor Rate Limit Headers Always check the `X-RateLimit-Remaining` header in your responses to track how many requests you have left. ```csharp // Example: Check remaining requests var remaining = response.Headers.GetValues("X-RateLimit-Remaining").FirstOrDefault(); if (int.Parse(remaining) < 10) { // Approaching limit - slow down requests } ``` #### 2. Implement Exponential Backoff When you receive a 429 response, implement exponential backoff retry logic: ```csharp int retryCount = 0; int maxRetries = 3; int baseDelay = 1000; // 1 second while (retryCount < maxRetries) { var response = await SendRequest(); if (response.StatusCode == 429) { var retryAfter = response.Headers.GetValues("Retry-After").FirstOrDefault(); var delay = int.Parse(retryAfter) * 1000; // Convert to milliseconds // Use exponential backoff if Retry-After not available if (delay == 0) { delay = baseDelay * (int)Math.Pow(2, retryCount); } await Task.Delay(delay); retryCount++; continue; } return response; // Success } ``` #### 3. Cache Responses When Possible Reduce API calls by caching responses that don't change frequently: - Product catalogs - Category listings - Configuration data #### 4. Batch Requests Instead of making multiple individual requests, use batch endpoints when available: - Use bulk operations for creating or updating multiple resources - Combine related data requests where the API supports it #### 5. Implement Request Queuing For high-volume applications, implement a request queue to control the rate of outgoing requests: ```csharp // Example: Simple rate limiter using SemaphoreSlim private static SemaphoreSlim rateLimiter = new SemaphoreSlim(10, 10); // 10 concurrent requests private static Timer resetTimer; public async Task<HttpResponseMessage> MakeRateLimitedRequest(string url) { await rateLimiter.WaitAsync(); try { return await httpClient.GetAsync(url); } finally { // Release semaphore after a delay to maintain rate _ = Task.Delay(200).ContinueWith(_ => rateLimiter.Release()); // 50 requests/10 seconds = 200ms between requests } } ``` #### 6. Spread Requests Over Time Avoid burst traffic patterns: - **Don't**: Send 50 requests at the start of each 10-second window - **Do**: Distribute requests evenly throughout the 10-second window (approximately 1 request every 200ms) #### 7. Handle 429 Responses Gracefully Never ignore 429 responses. Always: 1. Log the rate limit event 2. Respect the `Retry-After` header 3. Notify relevant parties if consistently hitting limits 4. Consider requesting a higher rate limit if needed ### Requesting Higher Rate Limits If your application consistently requires more than the default rate limit: 1. **Contact Support** - Create a ticket at https://infigosoftware.zendesk.com/hc/en-us/requests/new - Provide details about your use case and expected request volume 2. **Provide Justification** - Explain why higher limits are needed - Describe the business value and use case - Demonstrate that you've implemented rate limiting best practices 3. **Review and Approval** - Our team will review your request - Higher limits may require a specific agreement or subscription tier --- ## Security Best Practices ### 1. Protect Your API Token - **Never** commit API tokens to version control - Store tokens in environment variables or secure configuration systems - Use secrets management tools (Azure Key Vault, AWS Secrets Manager, etc.) - Rotate tokens periodically ### 2. Use HTTPS Only - **Always** use HTTPS endpoints - Never send API tokens over unencrypted HTTP connections ### 3. Implement Proper Error Handling - Don't expose API tokens in error messages or logs - Log authentication failures for security monitoring - Implement proper exception handling for network errors ### 4. Monitor API Usage - Track API response times and error rates - Set up alerts for unusual patterns or excessive 429 responses - Review logs regularly for security anomalies ### 5. Validate Responses - Always validate API responses before processing - Check HTTP status codes - Verify response content types and structure --- ## Troubleshooting ### Common Issues \| Issue \| Cause \| Solution \| \|-------\|-------\|----------\| \| 401 Unauthorized \| Invalid or missing API token \| Verify token is correct and included in Authorization header \| \| 403 Forbidden \| Token doesn't have required permissions \| Contact support to verify token permissions \| \| 429 Too Many Requests \| Rate limit exceeded \| Implement backoff strategy, reduce request frequency \| \| 500 Internal Server Error \| Server-side issue \| Retry with exponential backoff, contact support if persistent \| ### Getting Help If you encounter issues with authentication or rate limiting: 1. **Check Documentation**: Review this guide and API documentation 2. **Review Headers**: Examine request/response headers for diagnostic information 3. **Contact Support**: Create a ticket at https://infigosoftware.zendesk.com/hc/en-us/requests/new Include in your support ticket: - API Token (first/last 4 characters only) - Timestamp of the issue - Request details (endpoint, method, headers) - Response status code and headers - Any error messages received --- ## Additional Resources - API Documentation: [Link to main API docs] - Postman Guide: https://infigosoftware.zendesk.com/hc/en-us/articles/360048785512 - Support Desk: https://infigosoftware.zendesk.com/hc/en-us/requests/new --- *Last Updated: November 2025*

Type: `string`

### InfigoAccountAliasSslMode

SSL provisioning mode for a storefront binding. Possible values: - `0` - Unknown - SSL provisioning mode not specified. - `1` - ByInfigo - Infigo auto-provisions and renews the SSL certificate. - `2` - ByCustomer - Customer manages the SSL certificate.

Type: `integer` enum: `0`, `1`, `2`

### InfigoAccountAliasType

Type of storefront binding: an alias hostname or a fully-qualified domain. Possible values: - `0` - Alias - Alias binding (alternate hostname for the storefront). - `1` - Domain - Domain binding (fully-qualified domain mapped to the storefront).

Type: `integer` enum: `0`, `1`

### InfigoAdditionalShippingChargeType

Determines how an additional shipping charge is applied to an order line. Possible values: - `0` - PerUnit - Apply the additional shipping charge per unit (multiplied by quantity). - `1` - PerOrderLine - Apply the additional shipping charge once per order line regardless of quantity.

Type: `integer` enum: `0`, `1`

### InfigoApiAdditionalAddress

One delivery address of a split order line and the quantity delivered to it.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Address` | [`InfigoApiAddress`](infigo-api-schemas.md#infigoapiaddress) | yes | yes | The delivery address. |
| `Quantity` | `integer` | yes |  | The quantity delivered to this address; at least 1. |

### InfigoApiAddress

Address model representing a customer's billing or shipping address. Used for order fulfillment, invoicing, and customer address book management.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Id` | `integer` |  | yes | The unique identifier of the address. Null when creating a new address. |
| `FirstName` | `string` |  | yes | The first name of the address recipient. |
| `LastName` | `string` |  | yes | The last name of the address recipient. |
| `CompanyName` | `string` |  | yes | The company/organization name at this address. |
| `AddressLine1` | `string` |  | yes | The primary address line (street address, building number). |
| `AddressLine2` | `string` |  | yes | The secondary address line (suite, floor, apartment, etc.). |
| `Town` | `string` |  | yes | The city or town name. |
| `ZipPostalCode` | `string` |  | yes | The ZIP or postal code. |
| `StateProvince` | `string` |  | yes | The state, province, or region name. |
| `Country` | `string` |  | yes | The country name or ISO country code. |
| `Telephone` | `string` |  | yes | The telephone/phone number at this address. |
| `FaxNumber` | `string` |  | yes | The fax number at this address. |
| `Email` | `string` |  | yes | The email address associated with this address. |
| `IsUsableAsShippingAddress` | `boolean` |  | yes | Indicates whether this address can be selected as a shipping destination. |
| `IsUsableAsBillingAddress` | `boolean` |  | yes | Indicates whether this address can be selected as a billing address. |
| `IsEditableName` | `boolean` |  | yes | Indicates whether the customer can edit the name fields of this address. |
| `IsEditableAddress` | `boolean` |  | yes | Indicates whether the customer can edit the address fields. |
| `IsEditableCompany` | `boolean` |  | yes | Indicates whether the customer can edit the company name field. |
| `IsEditableContact` | `boolean` |  | yes | Indicates whether the customer can edit the contact fields (phone, email, fax). |
| `MisConfigurations` | [`InfigoApiMisConfig`](infigo-api-schemas.md#infigoapimisconfig)[] |  | yes | This will include the reference/link between this entity and an external system, with management handled by a MIS Plugin. |

### InfigoApiAddressBookModel

Represents an address book that contains a collection of addresses for API operations. Address books can be shared across users or restricted to specific users with validation options.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Id` | `integer` |  | yes | The unique identifier of the address book. Null when creating a new address book. |
| `Name` | `string` |  | yes | The name of the address book for display and identification purposes. |
| `Description` | `string` |  | yes | A detailed description of the address book's purpose and contents. |
| `ValidateRecords` | `boolean` |  |  | Indicates whether addresses in this address book should be validated against address validation rules. |
| `AvailableForEveryone` | `boolean` |  |  | Indicates whether this address book is accessible to all users or restricted to specific users. |

### InfigoApiAddressBookSimpleModel

An address book reference.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Id` | `integer` |  |  | The unique identifier of the address book. |
| `Name` | `string` |  | yes | The name of the address book. |
| `Description` | `string` |  | yes | The description of the address book. |
| `ValidateRecords` | `boolean` |  |  | True when the address book's records are validated. |
| `AvailableForEveryone` | `boolean` |  |  | True when the address book is available to every customer. |

### InfigoApiAuthenticationTokenModelResult

Response model containing a newly generated API authentication token. The token can be used to authenticate subsequent API requests for the storefront.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `ApiKey` | `string` |  | yes | The generated API key/token string. Store this securely as it cannot be retrieved again. Use this token in the Authorization header for API requests: 'Authorization: Bearer {ApiKey}' |

### InfigoApiBaseTierPrice

Represents a tier price point for quantity-based pricing. Defines a minimum quantity threshold and the corresponding unit price at that quantity level.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Quantity` | `integer` |  |  | The minimum quantity required to qualify for this tier price. When order quantity meets or exceeds this value, the tier price applies. |
| `Price` | `number(decimal)` |  |  | The unit price per item at this quantity tier. Lower prices at higher quantities provide volume discounts. |

### InfigoApiBatchJobsModel

Request model for enqueueing batch jobs for asynchronous processing. Allows submitting multiple jobs of various types to be processed in the background.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `CallbackUrl` | `string` |  | yes | Optional webhook URL to be notified when all jobs in this batch are complete. The system will POST completion status to this URL. |
| `IncludeJobsData` | `boolean` |  | yes | When true, the response will include detailed job data for each queued job. Default is false for better performance with large batches. |
| `Jobs` | [`InfigoBatchEnqueueJob`](infigo-api-schemas.md#infigobatchenqueuejob)[] | yes | yes | The list of jobs to be queued for processing. Each job specifies its type, data format, and payload containing job-specific parameters. |

### InfigoApiBudget

A single budget entry applicable to a customer. Mirrors the admin Budgets tab.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Amount` | `number(decimal)` |  |  | The total budget amount. |
| `Used` | `number(decimal)` |  |  | The amount of the budget already consumed. |
| `Updated` | `string(date-time)` |  |  | When the budget was last updated (UTC). |
| `Created` | `string(date-time)` |  |  | When the budget was created (UTC). |

### InfigoApiCustomer

Full customer create/update API model. Contains personal details, addresses, roles, workflow approval settings, promotion data, and MIS integration data.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Password` | `string` |  | yes | The customer's password. Required when creating a new customer. When updating, leave null to keep existing password. Never returned in GET responses. |
| `TimeZoneId` | `string` |  | yes | The customer's timezone ID for localizing dates and times (e.g., 'Europe/London', 'America/New_York'). |
| `IsTaxExempt` | `boolean` |  | yes | Indicates whether the customer is exempt from tax calculations. |
| `AffiliateId` | `integer` |  | yes | The affiliate ID if this customer was referred by an affiliate marketing partner. |
| `PrintLocationId` | `string` |  | yes | The ID of the preferred print location for this customer's orders. |
| `PrintLocationName` | `string` |  | yes | The display name of the customer's preferred print location. Read-only. |
| `AdditionalAttributes` | [`InfigoApiCustomerAttribute`](infigo-api-schemas.md#infigoapicustomerattribute)[] |  | yes | Additional custom attributes configured for customer records. |
| `PromotionCardNumber` | `string` |  | yes | The customer's loyalty/promotion card number. |
| `PromotionCardPoints` | `integer` |  | yes | The current points balance on the customer's promotion card. |
| `BillingAddress` | [`InfigoApiAddress`](infigo-api-schemas.md#infigoapiaddress) |  | yes | The customer's default billing address. |
| `ShippingAddress` | [`InfigoApiAddress`](infigo-api-schemas.md#infigoapiaddress) |  | yes | The customer's default shipping address. |
| `WorkflowTrustLevelEnabled` | `boolean` |  | yes | Indicates whether workflow trust level approval is enabled for this customer. |
| `WorkflowTrustLevel` | `number(decimal)` |  | yes | The customer's trust level threshold for automatic order approval. Orders above this value require approval. |
| `Approvers` | `string`[] |  | yes | List of customer identifiers who can approve orders for this customer. |
| `BudgetManagers` | `string`[] |  | yes | List of customer identifiers who manage budget for this customer. |
| `AdminContent` | `string` |  | yes | Administrative notes/content visible only in the admin panel. |
| `LastIpAddress` | `string` |  | yes | The IP address from the customer's last visit. |
| `LastVisitedPage` | `string` |  | yes | The last page URL visited by the customer. |
| `MisConfigurations` | [`InfigoApiMisConfig`](infigo-api-schemas.md#infigoapimisconfig)[] |  | yes | This will include the reference/link between this entity and an external system, with management handled by a MIS Plugin. |
| `LoginMessage` | `string` |  | yes | Custom message displayed to the customer upon login. |
| `Language` | `string` |  | yes | The customer's working language, specified as a language culture code (e.g., 'en-US'), two-letter ISO code (e.g., 'en'), or system name (e.g., 'English'). |
| `Currency` | `string` |  | yes | The customer's working currency, specified as a currency code (e.g., 'USD', 'EUR', 'GBP'). |
| `ApplyDefaultStyling` | `boolean` |  |  | Whether to apply default styling for this customer's editor experience. |
| `NotifyMis` | `boolean` |  |  | Whether to send notifications to MIS when this customer is created/updated. |
| `CustomCheckbox` | `boolean` |  | yes | Custom checkbox field for additional customer configuration. |
| `RewardPointsBalance` | `integer` |  | yes | The customer's current reward points balance. Read-only; use UpdateRewardPoints API to modify. |
| `AvailableBudgetTotal` | `number(decimal)` |  | yes | The customer's available budget total across all valid budgets. Only populated when the customer list is requested with includeBudgetData=true; otherwise null. Read-only. |
| `DepartmentId` | `integer` |  | yes | The identifier of the department the customer belongs to. For Create/Update use the Department field. Read-only. |
| `Addresses` | [`InfigoApiAddress`](infigo-api-schemas.md#infigoapiaddress)[] |  | yes | Array of all addresses associated with this customer. |
| `Id` | `integer` |  | yes | Unique identifier of the customer. |
| `Guid` | `string(uuid)` |  | yes | Globally unique identifier of the customer. |
| `Username` | `string` |  | yes | Username used by the customer to log in. |
| `Email` | `string` |  | yes | Email address of the customer. |
| `Active` | `boolean` |  | yes | Indicates whether the customer account is active. |
| `Status` | [`InfigoApiCustomerStatus`](infigo-api-schemas.md#infigoapicustomerstatus) |  |  | Current status of the customer account. Possible values: - `0` - NotActive - Account is deactivated; customer cannot log in or access the storefront. - `1` - Active - Account is active; customer can log in and place orders normally. - `2` - Invited - Customer has been invited but has not yet completed account activation. |
| `Title` | `string` |  | yes | Customer's title, e.g. Mr, Mrs, Dr. |
| `Gender` | `string` |  | yes | Gender of the customer. |
| `FullName` | `string` |  | yes | Full name of the customer. |
| `FirstName` | `string` |  | yes | First name of the customer. |
| `LastName` | `string` |  | yes | Last name of the customer. |
| `DateOfBirth` | `string(date-time)` |  | yes | Date of birth of the customer. |
| `Custom1` | `string` |  | yes | Storefront-defined custom field 1. |
| `Custom2` | `string` |  | yes | Storefront-defined custom field 2. |
| `Custom3` | `string` |  | yes | Storefront-defined custom field 3. |
| `IsAdmin` | `boolean` |  |  | Indicates whether the customer has administrator privileges. |
| `CustomerRoles` | `string`[] |  | yes | System names of the customer roles assigned to the customer (internal role identifiers, not display names). |
| `Department` | `string` |  | yes | Department the customer belongs to. In Create/Update you can supply the department id or name to assign to customer. |
| `VatNumber` | `string` |  | yes | VAT number associated with the customer. |
| `VatNumberStatus` | `integer` |  | yes | Validation status of the customer's VAT number. |
| `CompanyName` | `string` |  | yes | Company name associated with the customer. |
| `AddressLine1` | `string` |  | yes | First line of the customer's address. |
| `AddressLine2` | `string` |  | yes | Second line of the customer's address. |
| `City` | `string` |  | yes | City of the customer's address. |
| `ZipPostalCode` | `string` |  | yes | ZIP or postal code of the customer's address. |
| `StateProvince` | `string` |  | yes | Abbreviation of the customer's state or province (e.g. 'CA', 'NY') — not the full name. |
| `Country` | `string` |  | yes | Country of the customer's address. |
| `Phone` | `string` |  | yes | Phone number of the customer. |
| `Fax` | `string` |  | yes | Fax number of the customer. |
| `CreatedOn` | `string(date-time)` |  | yes | Date and time the customer account was created. |
| `LastActivityDate` | `string(date-time)` |  | yes | Date and time of the customer's last activity. |

### InfigoApiCustomerAttribute

Custom attribute key-value pair for storing additional customer data. Used for custom fields configured for customer records.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Key` | `string` | yes | yes | The attribute key/name identifying the custom field. |
| `Value` | `string` |  | yes | The value stored for this custom attribute. |

### InfigoApiCustomerOrderBy

Fields available to sort customers by. Possible values: - `0` - Id - Sort by customer identifier. - `1` - FirstName - Sort by customer first name. - `2` - LastName - Sort by customer last name. - `3` - Email - Sort by customer email address.

Type: `integer` enum: `0`, `1`, `2`, `3`

### InfigoApiCustomerSimpleModel

A customer reference.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Id` | `integer` |  |  | The unique identifier of the customer. |

### InfigoApiCustomerSsoResult

Response model containing Single Sign-On (SSO) authentication results for a customer. Includes the login URL for automatic authentication, authentication token details, and a flag indicating whether a new user account was created during the SSO process.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `CreatedUser` | `boolean` |  |  | Indicates whether a new customer account was created during this SSO request. When true, the customer did not exist previously and was automatically provisioned. When false, an existing customer account was matched and authenticated. Use this flag to trigger onboarding workflows for new users or customize the post-login experience. |
| `LoginUrl` | `string` |  | yes | The fully-qualified URL that will automatically authenticate the user when accessed. This URL contains the authentication token and handles the complete login flow. Redirect the user's browser to this URL to establish their authenticated session. The URL includes any return/error URLs specified in the original SSO request. |
| `Token` | [`InfigoApiCustomerToken`](infigo-api-schemas.md#infigoapicustomertoken) |  | yes | Contains the authentication token details including the token value and cookie name. Use these values for manual session management or to set authentication cookies directly instead of using the LoginUrl redirect approach. |

### InfigoApiCustomerStatus

Customer account status indicating the activation state and access permissions. Possible values: - `0` - NotActive - Account is deactivated; customer cannot log in or access the storefront. - `1` - Active - Account is active; customer can log in and place orders normally. - `2` - Invited - Customer has been invited but has not yet completed account activation.

Type: `integer` enum: `0`, `1`, `2`

### InfigoApiCustomerToken

Contains authentication token information for establishing a customer session. Used in SSO responses to provide the necessary values for manual cookie-based authentication.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `CookieName` | `string` |  | yes | The name of the authentication cookie that should be set in the browser. This name is typically configured per storefront and must match exactly when setting the cookie. Example: '.ASPXFORMSAUTH' or a custom storefront-specific cookie name. |
| `Token` | `string` |  | yes | The encrypted authentication ticket value to be stored in the cookie. This token contains the user identity, expiration time, and other claims required for session validation. Set this as the cookie value with the CookieName to establish the authenticated session. The token has a limited validity period and should be used immediately. |

### InfigoApiCustomTags

Custom tags associated with this order for categorization and filtering.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `CustomTag1` | `string` |  | yes | First custom tag for categorization. Can be used for department, project, or cost center. |
| `CustomTag2` | `string` |  | yes | Second custom tag for additional categorization. |
| `CustomTag3` | `string` |  | yes | Third custom tag for additional categorization. |
| `CustomTag4` | `string` |  | yes | Fourth custom tag for additional categorization. |

### InfigoApiDepartment

Department details with its payment methods, shipping methods, addresses and address books.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Id` | `integer` |  |  | The unique identifier of the department. |
| `Name` | `string` |  | yes | The name of the department. |
| `Description` | `string` |  | yes | The description of the department. |
| `CostCode` | `string` |  | yes | The cost code of the department. |
| `PLCode` | `string` |  | yes | The P&L (profit and loss) code of the department. |
| `IsTaxExempt` | `boolean` |  |  | True when the department is exempt from tax. |
| `VatNumber` | `string` |  | yes | The VAT number of the department, or null when none is set. |
| `VatNumberStatus` | `integer` |  |  | The validation status of the department's VAT number: 0 Unknown, 10 Empty, 20 Valid, 30 Invalid. |
| `Custom1` | `string` |  | yes | Department custom field 1, or null when none is set. |
| `Custom2` | `string` |  | yes | Department custom field 2, or null when none is set. |
| `Custom3` | `string` |  | yes | Department custom field 3, or null when none is set. |
| `CustomCheckbox` | `boolean` |  |  | The department custom checkbox. |
| `EmailSender` | `string` |  | yes | The email sender name used for the department. |
| `SmsSender` | `string` |  | yes | The SMS sender name used for the department. |
| `UseDepartmentAddressExclusively` | `boolean` |  |  | True when the department's customers can only use the department addresses at checkout. |
| `ApproverCustomerId` | `integer` |  | yes | The customer identifier of the department approver, or null when no approver is assigned. |
| `MisConfigurations` | [`InfigoApiMisConfig`](infigo-api-schemas.md#infigoapimisconfig)[] |  | yes | The department's MIS external references. |
| `ExtraData` | map<string, `string`> |  |  | The department's extra data as key/value pairs. Keys matching Configuration > Settings > System > Limitation Settings > 'Exclusion List for API Extra Data' are left out. |
| `PaymentMethods` | [`InfigoApiPaymentMethodSimpleModel`](infigo-api-schemas.md#infigoapipaymentmethodsimplemodel)[] |  | yes | The active payment methods ticked on the department, whatever the 'Limit payment types by department' checkout setting says. |
| `ShippingMethods` | [`InfigoApiShippingMethodSimpleModel`](infigo-api-schemas.md#infigoapishippingmethodsimplemodel)[] |  | yes | The shipping options assigned to the department. |
| `Addresses` | [`InfigoApiDepartmentAddress`](infigo-api-schemas.md#infigoapidepartmentaddress)[] |  | yes | The department's addresses. |
| `AddressBooks` | [`InfigoApiAddressBookSimpleModel`](infigo-api-schemas.md#infigoapiaddressbooksimplemodel)[] |  | yes | The address books assigned to the department. |

### InfigoApiDepartmentAddress

A department address, with its display order and address type.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `OrderId` | `integer` |  |  | The display order of the address within the department. |
| `AddressType` | `string` |  | yes | The type of the department address: Default, Main, CustomerService, Finance, Marketing, Development, GoodsInward or GoodsOutward. |
| `IsBillingAddress` | `boolean` |  |  | True when this is the department's billing address. |
| `Id` | `integer` |  | yes | The unique identifier of the address. Null when creating a new address. |
| `FirstName` | `string` |  | yes | The first name of the address recipient. |
| `LastName` | `string` |  | yes | The last name of the address recipient. |
| `CompanyName` | `string` |  | yes | The company/organization name at this address. |
| `AddressLine1` | `string` |  | yes | The primary address line (street address, building number). |
| `AddressLine2` | `string` |  | yes | The secondary address line (suite, floor, apartment, etc.). |
| `Town` | `string` |  | yes | The city or town name. |
| `ZipPostalCode` | `string` |  | yes | The ZIP or postal code. |
| `StateProvince` | `string` |  | yes | The state, province, or region name. |
| `Country` | `string` |  | yes | The country name or ISO country code. |
| `Telephone` | `string` |  | yes | The telephone/phone number at this address. |
| `FaxNumber` | `string` |  | yes | The fax number at this address. |
| `Email` | `string` |  | yes | The email address associated with this address. |
| `IsUsableAsShippingAddress` | `boolean` |  | yes | Indicates whether this address can be selected as a shipping destination. |
| `IsUsableAsBillingAddress` | `boolean` |  | yes | Indicates whether this address can be selected as a billing address. |
| `IsEditableName` | `boolean` |  | yes | Indicates whether the customer can edit the name fields of this address. |
| `IsEditableAddress` | `boolean` |  | yes | Indicates whether the customer can edit the address fields. |
| `IsEditableCompany` | `boolean` |  | yes | Indicates whether the customer can edit the company name field. |
| `IsEditableContact` | `boolean` |  | yes | Indicates whether the customer can edit the contact fields (phone, email, fax). |
| `MisConfigurations` | [`InfigoApiMisConfig`](infigo-api-schemas.md#infigoapimisconfig)[] |  | yes | This will include the reference/link between this entity and an external system, with management handled by a MIS Plugin. |

### InfigoApiDepartmentDetailed

Department details with a page of its customers, its payment methods, shipping methods, addresses and address books.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Customers` | [`InfigoApiPagedResult_1_ApiCustomerSimpleModel`](infigo-api-schemas.md#infigoapipagedresult_1_apicustomersimplemodel) |  | yes | A page of the identifiers of the department's customers. Only Registered customers are returned, deleted customers are excluded. Paged by the customerPageIndex and customerPerPage parameters. |
| `Id` | `integer` |  |  | The unique identifier of the department. |
| `Name` | `string` |  | yes | The name of the department. |
| `Description` | `string` |  | yes | The description of the department. |
| `CostCode` | `string` |  | yes | The cost code of the department. |
| `PLCode` | `string` |  | yes | The P&L (profit and loss) code of the department. |
| `IsTaxExempt` | `boolean` |  |  | True when the department is exempt from tax. |
| `VatNumber` | `string` |  | yes | The VAT number of the department, or null when none is set. |
| `VatNumberStatus` | `integer` |  |  | The validation status of the department's VAT number: 0 Unknown, 10 Empty, 20 Valid, 30 Invalid. |
| `Custom1` | `string` |  | yes | Department custom field 1, or null when none is set. |
| `Custom2` | `string` |  | yes | Department custom field 2, or null when none is set. |
| `Custom3` | `string` |  | yes | Department custom field 3, or null when none is set. |
| `CustomCheckbox` | `boolean` |  |  | The department custom checkbox. |
| `EmailSender` | `string` |  | yes | The email sender name used for the department. |
| `SmsSender` | `string` |  | yes | The SMS sender name used for the department. |
| `UseDepartmentAddressExclusively` | `boolean` |  |  | True when the department's customers can only use the department addresses at checkout. |
| `ApproverCustomerId` | `integer` |  | yes | The customer identifier of the department approver, or null when no approver is assigned. |
| `MisConfigurations` | [`InfigoApiMisConfig`](infigo-api-schemas.md#infigoapimisconfig)[] |  | yes | The department's MIS external references. |
| `ExtraData` | map<string, `string`> |  |  | The department's extra data as key/value pairs. Keys matching Configuration > Settings > System > Limitation Settings > 'Exclusion List for API Extra Data' are left out. |
| `PaymentMethods` | [`InfigoApiPaymentMethodSimpleModel`](infigo-api-schemas.md#infigoapipaymentmethodsimplemodel)[] |  | yes | The active payment methods ticked on the department, whatever the 'Limit payment types by department' checkout setting says. |
| `ShippingMethods` | [`InfigoApiShippingMethodSimpleModel`](infigo-api-schemas.md#infigoapishippingmethodsimplemodel)[] |  | yes | The shipping options assigned to the department. |
| `Addresses` | [`InfigoApiDepartmentAddress`](infigo-api-schemas.md#infigoapidepartmentaddress)[] |  | yes | The department's addresses. |
| `AddressBooks` | [`InfigoApiAddressBookSimpleModel`](infigo-api-schemas.md#infigoapiaddressbooksimplemodel)[] |  | yes | The address books assigned to the department. |

### InfigoApiEditorLinkToRequest

Represents a request to link to the MegaEdit editor with optional variable data and configuration

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `BaseJobId` | `string` |  | yes | Optional BaseJob id. The variable items from the base job are fetched and merged with the ones in this request (with the new ones overriding). |
| `Quantity` | `integer` |  | yes | Quantity for the product. |
| `GenerateThumbnail` | `boolean` |  | yes | If true, a thumbnail with the variable values will be generated. |
| `ErrorUrl` | `string` |  | yes | Error URL for the iFrame to display in case of an authentication error. |
| `Customer` | `string` |  | yes | Optional Customer identifier. Either customer id, guid, or email/username. A new user will be created if nothing provided |
| `Product` | `string` |  | yes | Product Identifier (SKU or Infigo Product Id or BaseJobId). In case the BaseJobId provided, we will use the product that relates to the job. |
| `ProductAttributes` | map<string, `string`> |  | yes | Product Attributes (list of name/value pairs). |
| `VariableItems` | [`InfigoItem`](infigo-api-schemas.md#infigoitem)[] |  | yes | Variable list (list of variable set name/variable item name/value). |
| `NotificationUrl` | `string` |  | yes | Optional postback URL when the thumbnail is ready. |

### InfigoApiEditorResult

Represents the result of an editor link request containing job information and editor URLs

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `CustomerGuid` | `string(uuid)` |  |  | The unique identifier (GUID) of the customer associated with this editor session |
| `JobId` | `string` |  | yes | The unique identifier of the job created for this editor session |
| `EditorLink` | `string` |  | yes | The URL link to open the editor for this job |
| `ThumbnailLink` | `string` |  | yes | The optional URL link to the generated thumbnail image |
| `ProductDetails` | [`InfigoApiJobDetails`](infigo-api-schemas.md#infigoapijobdetails) |  | yes | Detailed information about the product/job |
| `ActionId` | `string(uuid)` |  | yes | The optional unique identifier (GUID) of the action associated with this editor session |

### InfigoApiErrorDetail

Details of a specific validation or field-level error.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Message` | `string` |  | yes | Description of what validation failed or what the error is. |
| `Field` | `string` |  | yes | Name of the field that caused the error, if applicable. |
| `AttemptedValue` | `object` |  | yes | The value that was provided and failed validation. |

### InfigoApiErrorDetailV2

Field-level error detail.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Message` | `string` |  | yes | Human-readable error message describing the validation failure. |
| `Field` | `string` |  | yes | The name of the field that caused the error, if applicable. |

### InfigoApiErrorModel

Represents a structured API error response containing a general error message and detailed validation errors.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Message` | `string` |  | yes | The general error message describing the overall nature of the error. |
| `Errors` | [`InfigoError`](infigo-api-schemas.md#infigoerror)[] |  | yes | A collection of specific validation errors that occurred during the request processing. |

### InfigoApiGetPriceItem

The price of the product for one requested quantity.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Quantity` | `integer` |  |  | The requested quantity. |
| `Price` | `number(decimal)` |  | yes | Unit price in the working currency that an order of this quantity is charged (discounts and tax display applied); null when the quantity could not be priced or cannot be ordered, such as a quantity based pricing product at a quantity that is not one of the customer's tiers. The reason, and any error a pricing script raised beside its price, is in ContextInfo.ErrorList. |

### InfigoApiGetPriceRequest

Get price request: the product, its attributes and 1 to 10 quantities.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `ProductSKU` | `string` |  | yes | Product or attribute combination SKU; must match NopProductId when both are sent. |
| `NopProductId` | `integer` |  | yes | Internal Nop product ID; send it, ProductSKU, or both. |
| `ProductVariantAttributes` | [`InfigoApiRecordOrderKeyValue`](infigo-api-schemas.md#infigoapirecordorderkeyvalue)[] |  | yes | Attribute selections, as in Record order line items. |
| `Quantities` | `integer`[] | yes | yes | 1 to 10 quantities, each above zero; duplicates are priced once. |

### InfigoApiGetPriceResponse

Get price response: one price per distinct quantity. Success is false when ContextInfo.ErrorList has any error, even when every quantity has a price; a quantity that could not be priced has Price null.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Prices` | [`InfigoApiGetPriceItem`](infigo-api-schemas.md#infigoapigetpriceitem)[] |  | yes | One entry per distinct requested quantity, in request order; Price is null for a quantity that could not be priced. |
| `Success` | `boolean` |  |  | Indicates whether the operation completed successfully. When false, check ContextInfo.ErrorList for error details. |
| `Code` | `string` |  | yes | A response code identifying the result type (e.g., 'OK', 'CREATED', 'ERROR'). |
| `ContextInfo` | [`InfigoContextInfo`](infigo-api-schemas.md#infigocontextinfo) |  | yes | Context information containing any errors, warnings, or messages from the operation. |
| `HelpUrl` | `string` |  | yes | URL to documentation or help resources for troubleshooting issues with this endpoint. |
| `Message` | `string` |  | yes | A human-readable message describing the result of the operation. |

### InfigoApiGetQuote

Represents detailed quote information retrieved from the API, including usage history and status.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `CreatedByCustomerId` | `string` |  | yes | The unique identifier of the customer who created this quote, if different from the quote owner. |
| `Usages` | [`InfigoUsages`](infigo-api-schemas.md#infigousages)[] |  | yes | A list of orders and jobs where this quote has been used. |
| `MisConfigurations` | [`InfigoApiMisConfig`](infigo-api-schemas.md#infigoapimisconfig)[] |  | yes | MIS (Management Information System) configuration settings for this quote. |
| `Status` | [`InfigoQuoteStatus`](infigo-api-schemas.md#infigoquotestatus) |  |  | The current status of the quote (e.g., Active, Expired, Used). Possible values: - `0` - Active - Quote is active and available for ordering. - `10` - Inactive - Quote is temporarily inactive and cannot be used. - `20` - Completed - Quote has been fulfilled; all allowed uses have been consumed. - `30` - Expired - Quote has passed its validity period and is no longer usable. - `40` - Archived - Quote has been archived for historical reference but cannot be used. - `60` - Deleted - Quote has been deleted from the system. |
| `Id` | `integer` |  |  | Quote ID. Ignored for create operations; required for updates. |
| `Name` | `string` | yes | yes | Display name for the quote. |
| `CreatedOnUtc` | `string(date-time)` |  |  | UTC timestamp when the quote was created. |
| `CustomReference` | `string` |  | yes | Custom reference code for external system integration. |
| `NopProductId` | `integer` |  |  | Product ID this quote applies to. |
| `ProductVariantAttributes` | [`InfigoApiProductVariantKeyValue`](infigo-api-schemas.md#infigoapiproductvariantkeyvalue)[] |  | yes | Product attribute selections for this quote. For text attributes, any string value is valid. For dropdown attributes, use a valid attribute value name. |
| `Quantity` | `integer` |  |  | Order quantity. Must respect product minimum/maximum quantity and pack quantity constraints. |
| `Price` | `number(decimal)` |  | yes | Fixed unit price override. When set, this price is used instead of calculated pricing. |
| `MarkupType` | [`InfigoQuoteMarkupType`](infigo-api-schemas.md#infigoquotemarkuptype) |  |  | Type of markup adjustment to apply to pricing. Possible values: - `0` - None - No markup applied; base price is used directly. - `1` - Percentage - Markup calculated as a percentage of the base price. - `2` - Absolute - Markup is a fixed monetary amount added to the base price. - `3` - Fixed - Override price; replaces calculated price with a fixed value. |
| `MarkupAmount` | `number(decimal)` |  | yes | Markup value. Interpretation depends on MarkupType: percentage, fixed amount, or absolute value. |
| `QuoteType` | [`InfigoQuoteUsageType`](infigo-api-schemas.md#infigoquoteusagetype) |  |  | Controls how many times and by whom the quote can be used. Possible values: - `0` - Infinite - Quote can be used unlimited times with no restrictions. - `1` - OneTime - Quote can only be used once, then becomes unavailable. - `2` - NTimes - Quote can be used a specific number of times as configured. - `3` - Request - Quote is a request that requires approval before use. |
| `MaxUsageCount` | `integer` |  | yes | Maximum number of times quote can be used. Applicable when QuoteType is NTimes. |
| `ParentQuoteId` | `integer` |  | yes | Parent quote ID for quote hierarchy/versioning. |
| `InfoText` | `string` |  | yes | Additional information text displayed to users. |
| `LifeSpanDays` | `integer` |  | yes | Quote validity period in days from creation date. |
| `MetaData` | [`InfigoQuoteMetaData`](infigo-api-schemas.md#infigoquotemetadata) |  | yes | Additional metadata for quote configuration. |
| `CatfishCustomerId` | `string` | yes | yes | The customer identifier is a required parameter for this API, and it can be one of the following values: - `Id`: Use the customer's unique numeric identifier by including it in the **path**. - `Guid`: Use the customer's unique globally-unique identifier (GUID). Include it in the **query string**. - `Username`: Use the customer's username. Include it in the **query string**. - `Email`: Use the customer's email address. Include it in the **query string**. |
| `CustomTag` | `string` |  | yes | Custom tag for filtering and categorization. |

### InfigoApiHistoricalOrder

Request model for importing a historical (back-dated) order through the dedicated import endpoint. Unlike RecordOrder, financial values are persisted verbatim, the creation date is supplied by the caller, and no customer email, Connect push or stock adjustment is performed.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `ExternalOrderId` | `string` |  | yes | External order identifier used for idempotency. Preferred but optional — if omitted, a deterministic OrderGuid is derived so re-runs still de-duplicate. Re-importing the same ExternalOrderId returns the existing order. |
| `CatfishCustomerId` | `string` | yes | yes | The customer identifier is a required parameter for this API, and it can be one of the following values: - `Id`: Use the customer's unique numeric identifier by including it in the **path**. - `Guid`: Use the customer's unique globally-unique identifier (GUID). Include it in the **query string**. - `Username`: Use the customer's username. Include it in the **query string**. - `Email`: Use the customer's email address. Include it in the **query string**. |
| `CreatedOnUtc` | `string(date-time)` | yes |  | The original (back-dated) creation date of the order in UTC. Persisted verbatim as the order's CreatedOnUtc. |
| `IsPaymentPaid` | `boolean` |  |  | Indicates whether the imported order should be marked as paid. When true, PaymentStatus is set to Paid and PaidDateUtc is recorded, but no MIS payment-status notification is sent. |
| `PaidDateUtc` | `string(date-time)` |  | yes | The date the order was paid in UTC. When omitted and IsPaymentPaid is true, CreatedOnUtc is used. |
| `PurchaseOrderNumber` | `string` |  | yes | The customer's purchase order number for their internal reference (B2B scenarios). |
| `CostCode` | `string` |  | yes | The cost code the order was billed against. Persisted verbatim; when omitted, the order has no cost code. |
| `CatfishDeliveryMethod` | `string` |  | yes | The delivery/shipping method system name recorded for this order. Informational only — no live rate is computed. |
| `PaymentMethodSystemName` | `string` |  | yes | The payment method system name recorded for this order. |
| `DeliveryAddress` | [`InfigoApiAddress`](infigo-api-schemas.md#infigoapiaddress) |  | yes | The shipping/delivery address. If provided it is cloned onto the order; if omitted, the customer's default address is cloned. |
| `BillingAddress` | [`InfigoApiAddress`](infigo-api-schemas.md#infigoapiaddress) |  | yes | The billing address. If provided it is cloned onto the order; if omitted, the customer's default address is cloned. |
| `OrderLineItems` | [`InfigoApiHistoricalOrderLine`](infigo-api-schemas.md#infigoapihistoricalorderline)[] | yes | yes | Order line items. Only StaticPDF and Nop product types are accepted in this iteration; other types are rejected. |
| `CheckoutAttributes` | [`InfigoApiRecordOrderKeyValue`](infigo-api-schemas.md#infigoapirecordorderkeyvalue)[] |  | yes | Checkout attribute values supplied as structured key-value pairs. Rendered into the stored XML and description server-side — never supplied as raw XML. |
| `ExtraData` | map<string, `string`> |  | yes | Additional key-value data to store with the order for integration purposes. |
| `CustomTags` | [`InfigoApiCustomTags`](infigo-api-schemas.md#infigoapicustomtags) |  | yes | Custom tags to categorize and filter this order. |
| `CustomData1` | `string` |  | yes | Custom data field for storing additional order-level information. |
| `AssignedDepartmentId` | `integer` |  | yes | Department to assign the imported order to. When omitted, falls back to the customer's current department (order sharing enabled) or last assigned department (sharing disabled). Must reference an existing department. |
| `CurrencyCode` | `string` |  | yes | The currency code the order was placed in (e.g., 'GBP'). Defaults to the customer's currency when omitted. |
| `CurrencyRate` | `number(decimal)` |  | yes | The currency exchange rate used at the time of the original order. Defaults to 1 when omitted. |
| `OrderSubtotalInclTax` | `number(decimal)` |  | yes | Order subtotal including tax. Persisted verbatim when supplied; computed from lines when null. |
| `OrderSubtotalExclTax` | `number(decimal)` |  | yes | Order subtotal excluding tax. Persisted verbatim when supplied; computed from lines when null. |
| `OrderSubTotalDiscountInclTax` | `number(decimal)` |  | yes | Order subtotal discount including tax. |
| `OrderSubTotalDiscountExclTax` | `number(decimal)` |  | yes | Order subtotal discount excluding tax. |
| `OrderShippingInclTax` | `number(decimal)` |  | yes | Shipping total including tax. |
| `OrderShippingExclTax` | `number(decimal)` |  | yes | Shipping total excluding tax. |
| `PaymentMethodAdditionalFeeInclTax` | `number(decimal)` |  | yes | Payment method additional fee including tax. |
| `PaymentMethodAdditionalFeeExclTax` | `number(decimal)` |  | yes | Payment method additional fee excluding tax. |
| `TaxRates` | [`InfigoApiTaxRate`](infigo-api-schemas.md#infigoapitaxrate)[] |  | yes | Tax rate breakdown supplied as structured entries. Rendered server-side into the Rate:Value:TaxCategoryId order format; each entry's TaxCategoryId must exist. Never derived from a single incl-excl figure. |
| `OrderTax` | `number(decimal)` |  | yes | Total order tax. Computed from TaxRates/lines when null. |
| `OrderDiscount` | `number(decimal)` |  | yes | Total order-level discount amount. |
| `OrderTotal` | `number(decimal)` |  | yes | The order grand total. Persisted verbatim when supplied; computed from the other figures when null. |
| `BudgetUsed` | `number(decimal)` |  | yes | Budget amount used against this order. Recorded on the order only — live budget balances are not re-decremented on backfill. |
| `RefundedAmount` | `number(decimal)` |  | yes | Amount refunded against this order. |
| `OrderProcessingFeeExclTax` | `number(decimal)` |  | yes | Order processing fee excluding tax. Recorded on the mandatory OrderMonetary row (zero when omitted). |
| `OrderProcessingFeeInclTax` | `number(decimal)` |  | yes | Order processing fee including tax. Recorded on the mandatory OrderMonetary row (zero when omitted). |
| `OrderLineHandlingFeeExclTax` | `number(decimal)` |  | yes | Order line handling fee excluding tax. Recorded on the mandatory OrderMonetary row (zero when omitted). |
| `OrderLineHandlingFeeInclTax` | `number(decimal)` |  | yes | Order line handling fee including tax. Recorded on the mandatory OrderMonetary row (zero when omitted). |
| `ShippingProcessingFee` | `number(decimal)` |  | yes | Shipping processing fee: tax-exempt per-country surcharge for the shipping destination. Recorded on the mandatory OrderMonetary row (zero when omitted). |

### InfigoApiHistoricalOrderLine

A single line item of a historical order import. Only StaticPDF and Nop product types are accepted. All per-line pricing columns are persisted verbatim; attributes are supplied as structured key-value pairs, never raw XML.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `NopProductId` | `integer` | yes |  | The internal Nop product (variant) ID identifying the product to add. Takes precedence over ProductSku. |
| `ProductSKU` | `string` |  | yes | The product SKU. Alternative to NopProductId for product identification. |
| `Quantity` | `integer` | yes |  | The quantity ordered for this line item. |
| `ProductVariantAttributes` | [`InfigoApiRecordOrderKeyValue`](infigo-api-schemas.md#infigoapirecordorderkeyvalue)[] |  | yes | Product variant attribute selections supplied as structured key-value pairs. Rendered into the stored XML and descriptions server-side. |
| `UnitPriceInclTax` | `number(decimal)` |  | yes | Unit price including tax. |
| `UnitPriceExclTax` | `number(decimal)` |  | yes | Unit price excluding tax. |
| `PriceInclTax` | `number(decimal)` |  | yes | Line total price including tax. |
| `PriceExclTax` | `number(decimal)` |  | yes | Line total price excluding tax. |
| `DiscountAmountInclTax` | `number(decimal)` |  | yes | Line discount amount including tax. |
| `DiscountAmountExclTax` | `number(decimal)` |  | yes | Line discount amount excluding tax. |
| `TierPricePart1` | `number(decimal)` |  | yes | Tier price component 1. |
| `TierPricePart2` | `number(decimal)` |  | yes | Tier price component 2. |
| `TierPricePart3` | `number(decimal)` |  | yes | Tier price component 3. |
| `TierPricePart4` | `number(decimal)` |  | yes | Tier price component 4. |
| `ProductCost` | `number(decimal)` |  | yes | Per-line product cost. No order-line cost column exists, so this is recorded against the order's OrderMonetary. |
| `Sku` | `string` |  | yes | The SKU recorded against the order line (overrides the product's SKU when supplied). |
| `DisplayOrder` | `integer` |  | yes | The display order of this line within the order. |
| `PackQuantity` | `integer` |  | yes | The pack quantity for this line. |
| `IsCancelled` | `boolean` |  | yes | Whether this line is cancelled. |
| `ShippedQuantity` | `integer` |  | yes | The quantity already shipped for this line. |
| `Notes` | `string` |  | yes | Free-text notes recorded against this line. |
| `DeliveryType` | `string`[] |  | yes | Delivery type identifiers for this line item. |
| `DispatchBy` | `string(date-time)` |  | yes | The date this line was dispatched, in UTC. |
| `DeliverBy` | `string(date-time)` |  | yes | The date this line was delivered, in UTC. |
| `CustomTags` | [`InfigoApiCustomTags`](infigo-api-schemas.md#infigoapicustomtags) |  | yes | Custom tags for categorizing and filtering this order line item. |
| `CustomData1` | `string` |  | yes | Custom data field for storing additional line item-level information. |
| `ExtraData` | map<string, `string`> |  | yes | Additional key-value data to store with this line item for integration purposes. |

### InfigoApiJobDetails

Detailed information about the product/job

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `ProductId` | `integer` |  |  | The Infigo product ID identifying which product this job is for. |
| `ProductSku` | `string` |  | yes | The SKU (Stock Keeping Unit) of the product being edited in this job. |
| `ProductAttributes` | map<string, `string`> |  |  | Dictionary of selected product attributes and their values for this job. Keys are attribute names, values are the selected option values (e.g., 'Size' => 'A4', 'Color' => 'Red'). |
| `Variables` | [`InfigoItem`](infigo-api-schemas.md#infigoitem)[] |  | yes | Array of variable items containing the variable set name, variable name, and value. These represent customizable fields in the product template (e.g., text fields, images). |

### InfigoApiMisConfig

MIS configuration entry linking an entity to an external system. Used for integration with print MIS, ERP, and other business systems.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `PluginSystemName` | `string` | yes | yes | The system name of the MIS plugin that this configuration applies to (e.g., 'Mis.TharsternEstimatePro', 'Mis.PrintIQ', 'Mis.Cerm'). |
| `ExternalId` | `string` | yes | yes | The external identifier used by the MIS system to reference this entity. Format depends on the specific MIS integration. |

### InfigoApiNotFoundErrorResponse

JSON 404 body written by endpoints that report a missing resource as an error object: {"error": {"code": 404, "message": "..."}}.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `error` | [`InfigoApiNotFoundErrorResponseDetail`](infigo-api-schemas.md#infigoapinotfounderrorresponsedetail) |  | yes | The not-found error details. |

### InfigoApiNotFoundErrorResponseDetail

The not-found error details.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `code` | `integer` |  |  | The HTTP status code, always 404. |
| `message` | `string` |  | yes | A human-readable description of what could not be found. |

### InfigoApiOrderDirection

Sort direction for API results. Possible values: - `0` - Asc - Sort results in ascending order. - `1` - Desc - Sort results in descending order.

Type: `integer` enum: `0`, `1`

### InfigoApiOrderLineAdditionalAddresses

The delivery addresses of one record order line under split shipping.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `OrderLineId` | `string` | yes | yes | OrderLineItems[].Id of the line; one entry per line. |
| `Addresses` | [`InfigoApiAdditionalAddress`](infigo-api-schemas.md#infigoapiadditionaladdress)[] | yes | yes | Addresses and quantities; the quantities must add up to the line quantity. |

### InfigoApiOrderLineFile

A PDF for one part of a multipart order line; must meet the part's page rules and the maximum upload size.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Name` | `string` |  | yes | Internal name of the product part (case-insensitive); required when the product has several upload parts. Repeat it for repeated sections. |
| `PdfExternalUrl` | `string` | yes | yes | Public http or https URL of the PDF. |
| `PdfHash` | `string` |  | yes | MD5 hex hash of the PDF; a mismatch fails with invalid_pdfHash. |

### InfigoApiOrderLineItem

Represents a single line item in an order recorded through the API. Contains product identification, quantity, job reference, and customization data.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `ProductSKU` | `string` |  | yes | The product SKU (Stock Keeping Unit) identifying which product to order. Used to match the line item to a catalog product. |
| `NopProductId` | `integer` |  |  | The internal Nop product ID. Alternative to ProductSku for product identification. Takes precedence over ProductSku if both are provided. |
| `PdfExternalUrl` | `string` |  | yes | Deprecated: use Files. URL of the PDF for a multipart product line; ignored when JobId is set. |
| `ProductVariantAttributes` | [`InfigoApiRecordOrderKeyValue`](infigo-api-schemas.md#infigoapirecordorderkeyvalue)[] |  | yes | List of product variant attribute selections for this line item. Each entry represents a selected option (e.g., size, color, paper type). |
| `PdfHash` | `string` |  | yes | Deprecated: use Files[].PdfHash. MD5 hex hash the PDF at PdfExternalUrl must match. |
| `Quantity` | `integer` |  |  | The quantity of items to order for this line item. |
| `ShippedQuantity` | `integer` |  |  | The quantity that has already been shipped. Used for partial fulfillment tracking. |
| `JobId` | `string` |  | yes | The Job ID reference linking this order line to an editor job. Can be a number or a number with type prefix (e.g., 'ME_12345'). |
| `ExtraData` | map<string, `string`> |  |  | Additional key-value data to store with this line item for integration purposes. |
| `CustomTags` | [`InfigoApiCustomTags`](infigo-api-schemas.md#infigoapicustomtags) |  | yes | Custom tags for categorizing and filtering this order line item. |
| `CustomData1` | `string` |  | yes | Custom data field for storing additional line item-level information. |
| `DeliveryType` | `string`[] |  | yes | Array of delivery type identifiers for this line item. Determines how the item should be fulfilled (e.g., 'download', 'ship'). |
| `CustomName` | `string` |  | yes | Line name shown instead of the product name; trimmed, then at most 254 characters, and not empty or whitespace. Overrides a name from a product attribute linked to the custom name. |
| `Files` | [`InfigoApiOrderLineFile`](infigo-api-schemas.md#infigoapiorderlinefile)[] |  | yes | PDFs of a multipart product line: one per part, or several for a part with repeated sections. Cannot be combined with PdfExternalUrl or JobId. |
| `Id` | `string` |  | yes | Caller-chosen line id, used only to link AdditionalAddresses; must be unique among the order lines when AdditionalAddresses is sent. Not stored. |

### InfigoApiOrderProcessingFeeType

How an order fee is calculated: a fixed amount, a percentage of the order subtotal, or a percentage of the order total. Possible values: - `0` - Absolute - Fixed amount in the store currency. - `1` - Percent - Percentage of the order subtotal. - `2` - PercentOfOrderTotal - Percentage of the order total, excluding the order fee itself.

Type: `integer` enum: `0`, `1`, `2`

### InfigoApiPagedResult_1_ApiCustomer

Paginated result wrapper.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Data` | [`InfigoApiCustomer`](infigo-api-schemas.md#infigoapicustomer)[] |  | yes | The list of items for the current page. |
| `PerPage` | `integer` |  |  | Number of items per page. |
| `PageIndex` | `integer` |  |  | Zero-based index of the current page. |
| `TotalCount` | `integer` |  |  | Total number of items across all pages. |
| `TotalPages` | `integer` |  |  | Total number of pages. |

### InfigoApiPagedResult_1_ApiCustomerSimpleModel

A page of the identifiers of the department's customers. Only Registered customers are returned, deleted customers are excluded. Paged by the customerPageIndex and customerPerPage parameters.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Data` | [`InfigoApiCustomerSimpleModel`](infigo-api-schemas.md#infigoapicustomersimplemodel)[] |  | yes | The list of items for the current page. |
| `PerPage` | `integer` |  |  | Number of items per page. |
| `PageIndex` | `integer` |  |  | Zero-based index of the current page. |
| `TotalCount` | `integer` |  |  | Total number of items across all pages. |
| `TotalPages` | `integer` |  |  | Total number of pages. |

### InfigoApiPagedResult_1_ApiDepartment

Paginated result wrapper.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Data` | [`InfigoApiDepartment`](infigo-api-schemas.md#infigoapidepartment)[] |  | yes | The list of items for the current page. |
| `PerPage` | `integer` |  |  | Number of items per page. |
| `PageIndex` | `integer` |  |  | Zero-based index of the current page. |
| `TotalCount` | `integer` |  |  | Total number of items across all pages. |
| `TotalPages` | `integer` |  |  | Total number of pages. |

### InfigoApiPaymentMethodSimpleModel

A payment method.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `SystemName` | `string` |  | yes | The system name of the payment method. |
| `MethodName` | `string` |  | yes | The display name of the payment method. |

### InfigoApiProductGroupInfo

Product group information model containing all configuration and pricing details for a product group. Product groups allow managing multiple related products with shared attributes, pricing, and availability settings.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `GroupId` | `integer` |  |  | The unique identifier of the product group. |
| `AdminComment` | `string` |  | yes | Administrative comment or notes about this product group. Visible only in admin panel, not shown to customers. |
| `Name` | `string` |  | yes | The descriptive name of the product group displayed to customers and admins. |
| `AvailableStartDateTimeUtc` | `string(date-time)` |  | yes | The start date and time (UTC) when products in this group become available for purchase. Products are not orderable before this time. |
| `AvailableEndDateTimeUtc` | `string(date-time)` |  | yes | The end date and time (UTC) when products in this group are no longer available for purchase. Products cannot be ordered after this time. |
| `DefaultBasketQuantity` | `integer` |  |  | The default quantity pre-filled in the shopping cart when adding products from this group. |
| `MinimumBasketQuantity` | `integer` |  |  | The minimum quantity that must be ordered for products in this group. |
| `MaximumBasketQuantity` | `integer` |  |  | The maximum quantity that can be ordered for products in this group. |
| `OrderPackQuantity` | `integer` |  |  | The pack quantity for products in this group. Determines quantity increments based on QuantitySelectorMode (e.g., pack of 10, pack of 25). |
| `QuantitySelectorMode` | [`InfigoApiQuantitySelectorMode`](infigo-api-schemas.md#infigoapiquantityselectormode) |  |  | Defines how quantity selection works for products in this group. Controls whether customers order by units, packs, or other measures. Possible values: - `0` - Units - Select quantity as individual units (1, 2, 3, etc.). - `1` - Packs - Select quantity as packs; each pack contains OrderPackQuantity units. |
| `Price` | `number(decimal)` |  |  | The base price for products in this group. May be overridden by tier pricing if HasQuantityBasedPricing is enabled. |
| `OrderProcessingFee` | `number(decimal)` |  |  | Order fee charged once per order for products in this group. When several products define one, only the highest is applied. |
| `OrderProcessingFeeType` | [`InfigoApiOrderProcessingFeeType`](infigo-api-schemas.md#infigoapiorderprocessingfeetype) |  |  | How OrderProcessingFee is calculated: a fixed amount, a percentage of the order subtotal, or a percentage of the order total. Possible values: - `0` - Absolute - Fixed amount in the store currency. - `1` - Percent - Percentage of the order subtotal. - `2` - PercentOfOrderTotal - Percentage of the order total, excluding the order fee itself. |
| `OrderLineHandlingFee` | `number(decimal)` |  |  | Job fee charged once for each order line of a product in this group. |
| `ProductHandlingFee` | `number(decimal)` |  |  | Product fee charged once per order for each distinct product in this group. |
| `HasQuantityBasedPricing` | `boolean` |  | yes | Indicates whether quantity-based tier pricing is enabled for products in this group. When true, prices decrease at higher quantities as defined in TierPrices. |
| `ShowOrderlineTotal` | `boolean` |  |  | Indicates whether to display the total price per order line based on quantity. When true, shows total = price × quantity for each line item. |
| `TierPrices` | [`InfigoApiTierPrice`](infigo-api-schemas.md#infigoapitierprice)[] |  | yes | List of tier price points for quantity-based pricing. Each tier defines a quantity threshold and corresponding unit price. Only applies when HasQuantityBasedPricing is true. |
| `ProductAttributes` | [`InfigoProductAttributeInfo`](infigo-api-schemas.md#infigoproductattributeinfo)[] |  | yes | List of product attributes assigned to this group (e.g., size, color, material). Customers select from these attributes when ordering products from the group. |
| `AttributeCombinations` | [`InfigoProductGroupAttributeCombination`](infigo-api-schemas.md#infigoproductgroupattributecombination)[] |  | yes | List of attribute combinations that define valid selections and their specific configurations. Each combination can have unique SKU, price, stock, and other overrides. |
| `MisConfigurations` | [`InfigoApiMisConfig`](infigo-api-schemas.md#infigoapimisconfig)[] |  | yes | This will include the reference/link between this entity and an external system, with management handled by a MIS Plugin. |

### InfigoApiProductVariantKeyValue

Represents a product variant attribute as a key-value pair

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Key` | `string` |  | yes | Attribute name |
| `Value` | `string` |  | yes | Attribute value |

### InfigoApiQuantitySelectorMode

Quantity selection mode determining how customers specify order quantities. Possible values: - `0` - Units - Select quantity as individual units (1, 2, 3, etc.). - `1` - Packs - Select quantity as packs; each pack contains OrderPackQuantity units.

Type: `integer` enum: `0`, `1`

### InfigoApiQuoteCreate

Base model for quote operations containing common pricing and configuration properties.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `NumberOfClones` | `integer` |  | yes | This field specifies how many clones of the same quote should be created. |
| `CreatedByCustomerId` | `string` |  | yes | The customer identifier is a required parameter for this API, and it can be one of the following values: - `Id`: Use the customer's unique numeric identifier by including it in the **path**. - `Guid`: Use the customer's unique globally-unique identifier (GUID). Include it in the **query string**. - `Username`: Use the customer's username. Include it in the **query string**. - `Email`: Use the customer's email address. Include it in the **query string**. |
| `Id` | `integer` |  |  | Quote ID. Ignored for create operations; required for updates. |
| `Name` | `string` | yes | yes | Display name for the quote. |
| `CreatedOnUtc` | `string(date-time)` |  |  | UTC timestamp when the quote was created. |
| `CustomReference` | `string` |  | yes | Custom reference code for external system integration. |
| `NopProductId` | `integer` |  |  | Product ID this quote applies to. |
| `ProductVariantAttributes` | [`InfigoApiProductVariantKeyValue`](infigo-api-schemas.md#infigoapiproductvariantkeyvalue)[] |  | yes | Product attribute selections for this quote. For text attributes, any string value is valid. For dropdown attributes, use a valid attribute value name. |
| `Quantity` | `integer` |  |  | Order quantity. Must respect product minimum/maximum quantity and pack quantity constraints. |
| `Price` | `number(decimal)` |  | yes | Fixed unit price override. When set, this price is used instead of calculated pricing. |
| `MarkupType` | [`InfigoQuoteMarkupType`](infigo-api-schemas.md#infigoquotemarkuptype) |  |  | Type of markup adjustment to apply to pricing. Possible values: - `0` - None - No markup applied; base price is used directly. - `1` - Percentage - Markup calculated as a percentage of the base price. - `2` - Absolute - Markup is a fixed monetary amount added to the base price. - `3` - Fixed - Override price; replaces calculated price with a fixed value. |
| `MarkupAmount` | `number(decimal)` |  | yes | Markup value. Interpretation depends on MarkupType: percentage, fixed amount, or absolute value. |
| `QuoteType` | [`InfigoQuoteUsageType`](infigo-api-schemas.md#infigoquoteusagetype) |  |  | Controls how many times and by whom the quote can be used. Possible values: - `0` - Infinite - Quote can be used unlimited times with no restrictions. - `1` - OneTime - Quote can only be used once, then becomes unavailable. - `2` - NTimes - Quote can be used a specific number of times as configured. - `3` - Request - Quote is a request that requires approval before use. |
| `MaxUsageCount` | `integer` |  | yes | Maximum number of times quote can be used. Applicable when QuoteType is NTimes. |
| `ParentQuoteId` | `integer` |  | yes | Parent quote ID for quote hierarchy/versioning. |
| `InfoText` | `string` |  | yes | Additional information text displayed to users. |
| `LifeSpanDays` | `integer` |  | yes | Quote validity period in days from creation date. |
| `MetaData` | [`InfigoQuoteMetaData`](infigo-api-schemas.md#infigoquotemetadata) |  | yes | Additional metadata for quote configuration. |
| `CatfishCustomerId` | `string` | yes | yes | The customer identifier is a required parameter for this API, and it can be one of the following values: - `Id`: Use the customer's unique numeric identifier by including it in the **path**. - `Guid`: Use the customer's unique globally-unique identifier (GUID). Include it in the **query string**. - `Username`: Use the customer's username. Include it in the **query string**. - `Email`: Use the customer's email address. Include it in the **query string**. |
| `CustomTag` | `string` |  | yes | Custom tag for filtering and categorization. |

### InfigoApiQuoteEdit

Represents a request to edit an existing quote with updated properties.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Status` | [`InfigoQuoteStatus`](infigo-api-schemas.md#infigoquotestatus) |  |  | The updated status of the quote (e.g., Active, Expired). Possible values: - `0` - Active - Quote is active and available for ordering. - `10` - Inactive - Quote is temporarily inactive and cannot be used. - `20` - Completed - Quote has been fulfilled; all allowed uses have been consumed. - `30` - Expired - Quote has passed its validity period and is no longer usable. - `40` - Archived - Quote has been archived for historical reference but cannot be used. - `60` - Deleted - Quote has been deleted from the system. |
| `CreatedByCustomerId` | `string` |  | yes | The unique identifier of the customer who created this quote. |
| `Id` | `integer` |  |  | Quote ID. Ignored for create operations; required for updates. |
| `Name` | `string` | yes | yes | Display name for the quote. |
| `CreatedOnUtc` | `string(date-time)` |  |  | UTC timestamp when the quote was created. |
| `CustomReference` | `string` |  | yes | Custom reference code for external system integration. |
| `NopProductId` | `integer` |  |  | Product ID this quote applies to. |
| `ProductVariantAttributes` | [`InfigoApiProductVariantKeyValue`](infigo-api-schemas.md#infigoapiproductvariantkeyvalue)[] |  | yes | Product attribute selections for this quote. For text attributes, any string value is valid. For dropdown attributes, use a valid attribute value name. |
| `Quantity` | `integer` |  |  | Order quantity. Must respect product minimum/maximum quantity and pack quantity constraints. |
| `Price` | `number(decimal)` |  | yes | Fixed unit price override. When set, this price is used instead of calculated pricing. |
| `MarkupType` | [`InfigoQuoteMarkupType`](infigo-api-schemas.md#infigoquotemarkuptype) |  |  | Type of markup adjustment to apply to pricing. Possible values: - `0` - None - No markup applied; base price is used directly. - `1` - Percentage - Markup calculated as a percentage of the base price. - `2` - Absolute - Markup is a fixed monetary amount added to the base price. - `3` - Fixed - Override price; replaces calculated price with a fixed value. |
| `MarkupAmount` | `number(decimal)` |  | yes | Markup value. Interpretation depends on MarkupType: percentage, fixed amount, or absolute value. |
| `QuoteType` | [`InfigoQuoteUsageType`](infigo-api-schemas.md#infigoquoteusagetype) |  |  | Controls how many times and by whom the quote can be used. Possible values: - `0` - Infinite - Quote can be used unlimited times with no restrictions. - `1` - OneTime - Quote can only be used once, then becomes unavailable. - `2` - NTimes - Quote can be used a specific number of times as configured. - `3` - Request - Quote is a request that requires approval before use. |
| `MaxUsageCount` | `integer` |  | yes | Maximum number of times quote can be used. Applicable when QuoteType is NTimes. |
| `ParentQuoteId` | `integer` |  | yes | Parent quote ID for quote hierarchy/versioning. |
| `InfoText` | `string` |  | yes | Additional information text displayed to users. |
| `LifeSpanDays` | `integer` |  | yes | Quote validity period in days from creation date. |
| `MetaData` | [`InfigoQuoteMetaData`](infigo-api-schemas.md#infigoquotemetadata) |  | yes | Additional metadata for quote configuration. |
| `CatfishCustomerId` | `string` | yes | yes | The customer identifier is a required parameter for this API, and it can be one of the following values: - `Id`: Use the customer's unique numeric identifier by including it in the **path**. - `Guid`: Use the customer's unique globally-unique identifier (GUID). Include it in the **query string**. - `Username`: Use the customer's username. Include it in the **query string**. - `Email`: Use the customer's email address. Include it in the **query string**. |
| `CustomTag` | `string` |  | yes | Custom tag for filtering and categorization. |

### InfigoApiQuoteEntity

Quote information if this item was created from a quote.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Id` | `integer` |  |  |  |
| `CustomReference` | `string` |  | yes |  |

### InfigoApiRecordOrder

Request model for recording an order through the API. Used to create orders from external systems with complete control over line items, addresses, and order metadata.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `ExternalOrderId` | `string` |  | yes | The External Order ID serves as a unique identifier for each order, particularly when Infigo is configured to use it as a reference field. This uniqueness ensures that the same order is not placed more than once. This field is not required but is preferred — if omitted, a default GUID will be generated automatically. |
| `CallbackUrl` | `string` |  | yes | JSON POST webhook (see InfigoApiRecordOrderCallbackPayload). CreateNow: one per multipart line with its files' download and page check result, and shipping updates. ValidateAndCreate: one with the outcome, then shipping updates. Public http or https URL only (ValidateAndCreate fails otherwise with invalid_callbackUrl), sent once without retry. Record order only. |
| `CatfishCustomerId` | `string` | yes | yes | The customer identifier is a required parameter for this API, and it can be one of the following values: - `Id`: Use the customer's unique numeric identifier by including it in the **path**. - `Guid`: Use the customer's unique globally-unique identifier (GUID). Include it in the **query string**. - `Username`: Use the customer's username. Include it in the **query string**. - `Email`: Use the customer's email address. Include it in the **query string**. |
| `CatfishDeliveryMethod` | `string` |  | yes | The delivery/shipping method system name to use for this order (e.g., 'Shipping.FixedRate', 'FreeShipping'). If not specified, uses the default method. |
| `IsPaymentPaid` | `boolean` |  |  | Indicates whether the order should be marked as paid. When true, the order bypasses payment processing. |
| `PurchaseOrderNumber` | `string` |  | yes | The customer's purchase order number for their internal reference (B2B scenarios). |
| `CostCode` | `string` |  | yes | The cost code to bill this order against. If not provided, the order is recorded without a cost code. |
| `DeliveryAddress` | [`InfigoApiAddress`](infigo-api-schemas.md#infigoapiaddress) |  | yes | The shipping/delivery address for this order. If not provided, uses customer's default. |
| `BillingAddress` | [`InfigoApiAddress`](infigo-api-schemas.md#infigoapiaddress) |  | yes | The billing address for this order. If not provided, uses customer's default. |
| `OrderLineItems` | [`InfigoApiOrderLineItem`](infigo-api-schemas.md#infigoapiorderlineitem)[] | yes | yes | List of order line items to include in the order. Each item represents a product/job to be fulfilled. |
| `CheckoutAttributes` | [`InfigoApiRecordOrderKeyValue`](infigo-api-schemas.md#infigoapirecordorderkeyvalue)[] |  | yes | Checkout attribute values to apply to this order (e.g., gift wrapping, special instructions). |
| `ExtraData` | map<string, `string`> |  | yes | Additional key-value data to store with the order for integration purposes. |
| `CustomTags` | [`InfigoApiCustomTags`](infigo-api-schemas.md#infigoapicustomtags) |  | yes | Custom tags to categorize and filter this order. |
| `CustomData1` | `string` |  | yes | Custom data field for storing additional order-level information. |
| `RequestContextGroupId` | `integer` |  | yes | The request context group ID for grouping related orders. |
| `PaymentMethodSystemName` | `string` |  | yes | Optional payment method system name to associate with the order. When provided, this value is forwarded to the payment processing pipeline. When omitted or empty, the default empty-string fallback is used. |
| `IncludeOnlyValidShippingOptions` | `boolean` |  | yes | Default true: CatfishDeliveryMethod must match an available shipping option. False: it is used as given, with a shipping rate of 0. |
| `ValidatePricing` | `boolean` |  | yes | When true, no order is created if a line's pricing script fails or returns no price; errors have Location getPrice. Default false. |
| `Preflight` | `boolean` |  | yes | When true, every Files PDF is preflighted with its part's check profile, a failing file is run through the fix profile, and the order is created only if all pass. Requires ValidateAndCreate; a line PdfExternalUrl counts as that line's file. Default false. Record order only. |
| `ProcessingMode` | [`InfigoRecordOrderProcessingMode`](infigo-api-schemas.md#infigorecordorderprocessingmode) |  |  | CreateNow (default) creates the order before responding; its files are downloaded and checked afterwards. ValidateAndCreate answers request errors at once (400, no ActionId), otherwise responds with an ActionId, downloads and checks the files asynchronously and creates the order only if all pass. Name or integer value. Record order only. Possible values: - `0` - CreateNow - Validates the request and creates the order before responding; returns its CatfishOrderId. - `1` - ValidateAndCreate - Answers request errors at once (400, no ActionId); otherwise returns an ActionId, checks the files asynchronously, reports all errors together and creates the order only if every check passes. |
| `AdditionalAddresses` | [`InfigoApiOrderLineAdditionalAddresses`](infigo-api-schemas.md#infigoapiorderlineadditionaladdresses)[] |  | yes | Split shipping: delivery addresses per order line, linked by OrderLineItems[].Id; every line needs an entry, and split shipping must be configured on the storefront. Record order only. |

### InfigoApiRecordOrderCallbackPayload

Body POSTed to the record order CallbackUrl, and the action status Result of a ValidateAndCreate record order. CreateNow PDF download notifications use the same shape.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `CatfishOrderId` | `integer` |  | yes | Id of the created order; omitted when none. |
| `ExternalOrderId` | `string` |  | yes | The ExternalOrderId sent with the request. |
| `Status` | `string` |  | yes | Either success or fail. |
| `StatusMessage` | `string` |  | yes | Readable summary of the call, empty when the call succeeded. |
| `CurrentDateTime` | `string` |  | yes | The UTC time the call was created, in ISO 8601 format. |
| `ProductId` | `integer` |  | yes | Product of the line whose files are reported; omitted otherwise. |
| `ErrorList` | [`InfigoIApiError`](infigo-api-schemas.md#infigoiapierror)[] |  | yes | Errors that failed the request, or the failed files of a CreateNow line, as in Record order ContextInfo.ErrorList; omitted when none. |

### InfigoApiRecordOrderKeyValue

Key-value pair model used for product variant attributes and checkout attributes when recording orders through the API.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Key` | `string` | yes | yes | The attribute name or identifier. For product attributes, this is the attribute system name. |
| `Value` | `string` | yes | yes | The selected value for this attribute. For predefined options, use the option value or ID. |

### InfigoApiResponseObject

Standard API response wrapper containing operation result status, error information, and helpful links. Used as the base response type for many API operations.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Success` | `boolean` |  |  | Indicates whether the operation completed successfully. When false, check ContextInfo.ErrorList for error details. |
| `Code` | `string` |  | yes | A response code identifying the result type (e.g., 'OK', 'CREATED', 'ERROR'). |
| `ContextInfo` | [`InfigoContextInfo`](infigo-api-schemas.md#infigocontextinfo) |  | yes | Context information containing any errors, warnings, or messages from the operation. |
| `HelpUrl` | `string` |  | yes | URL to documentation or help resources for troubleshooting issues with this endpoint. |
| `Message` | `string` |  | yes | A human-readable message describing the result of the operation. |

### InfigoApiResultInfo

Detailed result information including customer GUID, job ID, edit link, thumbnail link, and job details.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `CustomerGuid` | `string(uuid)` |  |  | The unique GUID identifying the customer who owns this job. Used for customer-specific job retrieval and permissions. |
| `JobId` | `string` |  | yes | The unique job identifier assigned to this editor session. Can be used to retrieve, edit, or reference this specific job. |
| `EditLink` | `string` |  | yes | The URL to access the editor interface for this job. Customer can use this link to continue editing the product. |
| `ThumbnailLink` | `string` |  | yes | The URL to the generated thumbnail image for this job. Preview image showing the current state of the designed product. |
| `Details` | [`InfigoApiJobDetails`](infigo-api-schemas.md#infigoapijobdetails) |  | yes | Detailed information about the job including product ID, SKU, selected attributes, and variable values. |
| `ActionId` | `string(uuid)` |  | yes | Optional action identifier tracking this specific operation. Used for internal workflow and audit purposes. |

### InfigoApiShippingMethodSimpleModel

A shipping option, identified by its shipping provider and option name.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `SystemName` | `string` |  | yes | The system name of the shipping provider. |
| `OptionName` | `string` |  | yes | The name of the shipping provider's option. |

### InfigoApiTaxRate

Represents tax rate information for a product or order

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Rate` | `number(decimal)` |  |  | The tax rate as a decimal value (e.g., 0.10 for 10%) |
| `TaxCategoryId` | `integer` |  |  | The unique identifier of the tax category |
| `TaxCategoryName` | `string` |  | yes | The name of the tax category |
| `Value` | `number(decimal)` |  |  | The calculated tax value amount |

### InfigoApiThumbnailRequest

Request model for generating product thumbnails through the MegaEdit API. Inherits customer, product, attributes, and variable configuration from BaseMegaEditRequest.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Customer` | `string` |  | yes | Optional Customer identifier. Either customer id, guid, or email/username. A new user will be created if nothing provided |
| `Product` | `string` |  | yes | Product Identifier (SKU or Infigo Product Id or BaseJobId). In case the BaseJobId provided, we will use the product that relates to the job. |
| `ProductAttributes` | map<string, `string`> |  | yes | Product Attributes (list of name/value pairs). |
| `VariableItems` | [`InfigoItem`](infigo-api-schemas.md#infigoitem)[] |  | yes | Variable list (list of variable set name/variable item name/value). |
| `NotificationUrl` | `string` |  | yes | Optional postback URL when the thumbnail is ready. |

### InfigoApiThumbnailResponse

Response model returned after requesting a thumbnail generation. Contains success status, context information with errors if any, and the result details including thumbnail and edit links.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `ContextInfo` | [`InfigoContextInfo`](infigo-api-schemas.md#infigocontextinfo) |  | yes | Context information containing any errors, warnings, or messages from the thumbnail generation operation. |
| `ApiResult` | [`InfigoApiResultInfo`](infigo-api-schemas.md#infigoapiresultinfo) |  | yes | Detailed result information including customer GUID, job ID, edit link, thumbnail link, and job details. |
| `Success` | `boolean` |  |  |  |

### InfigoApiTierPrice

Tier pricing entry defining a price break at a specific quantity threshold. Used for volume-based pricing where larger orders receive discounts.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Quantity` | `integer` | yes |  | The minimum quantity threshold for this tier price to apply. When ordering this quantity or more, this price is used. |
| `Price` | `number(decimal)` | yes |  | The unit price applied when this tier quantity is reached or exceeded. |
| `Role` | `string` |  | yes | The customer role system name to restrict this tier price to. Omit to apply to all customers, or specify a role like 'Premium' or 'Wholesale'. |

### InfigoApiVariableItem

Represents a variable item with value and value type information

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Value` | `string` |  | yes | The value of the variable item |
| `ValueType` | `string` |  | yes | The data type of the variable value |
| `Id` | `integer` |  |  | The unique identifier of the variable item |
| `Name` | `string` |  | yes | The name of the variable item |
| `ContextType` | `integer` |  |  | The context type of the variable item (mirrors VariableItem.ContextType) |
| `Type` | `integer` |  |  | The variable type (mirrors VariableItem.VariableType) |

### InfigoApiVariableSet_1_ApiVariableItem

Represents a variable set containing header information and a list of variable items

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Set` | [`InfigoApiVariableSetHeader`](infigo-api-schemas.md#infigoapivariablesetheader) |  | yes | The header information for the variable set |
| `Items` | [`InfigoApiVariableItem`](infigo-api-schemas.md#infigoapivariableitem)[] |  | yes | The list of variable items in the set |

### InfigoApiVariableSet_1_BaseApiVariableItem

Represents a variable set containing header information and a list of variable items

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Set` | [`InfigoApiVariableSetHeader`](infigo-api-schemas.md#infigoapivariablesetheader) |  | yes | The header information for the variable set |
| `Items` | [`InfigoBaseApiVariableItem`](infigo-api-schemas.md#infigobaseapivariableitem)[] |  | yes | The list of variable items in the set |

### InfigoApiVariableSetHeader

The header information for the variable set

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Id` | `integer` |  |  | The unique identifier of the variable set |
| `Name` | `string` |  | yes | The name of the variable set |

### InfigoAssetDetail

Asset detail for multipart products.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Name` | `string` |  | yes | The name of the asset. |
| `Url` | `string` |  | yes | The download URL for the asset. |
| `PageCount` | `integer` |  | yes | The total number of pages in the asset. |
| `PageSizes` | [`InfigoPageSize`](infigo-api-schemas.md#infigopagesize)[] |  | yes | The list of page sizes for each page in the asset. |
| `MaxPageWidth` | `number(double)` |  |  | The maximum page width across all pages in the asset. |
| `MaxPageHeight` | `number(double)` |  |  | The maximum page height across all pages in the asset. |

### InfigoAssignAddressBookModel

Represents a request to assign an address book to a specific entity such as a customer or user group.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Id` | `integer` |  |  | The ID of the entity (e.g., customer ID, user group ID) to which the address book will be assigned. |
| `AddressBook` | [`InfigoApiAddressBookModel`](infigo-api-schemas.md#infigoapiaddressbookmodel) |  | yes | The address book details to be assigned to the specified entity. |
| `AssignAddressBookTo` | [`InfigoAssignAddressBookToEnum`](infigo-api-schemas.md#infigoassignaddressbooktoenum) |  |  | Specifies the type of entity this address book is being assigned to (e.g., Customer, UserGroup). Possible values: - `0` - Customer - Assign address book to a specific customer account. - `1` - Department - Assign address book to a department or organizational unit. - `2` - CustomerRole - Assign address book to a customer role group. |

### InfigoAssignAddressBookToEnum

Specifies the entity type to which an address book can be assigned. Possible values: - `0` - Customer - Assign address book to a specific customer account. - `1` - Department - Assign address book to a department or organizational unit. - `2` - CustomerRole - Assign address book to a customer role group.

Type: `integer` enum: `0`, `1`, `2`

### InfigoAssignAddressToEnum

Specifies the entity type to which an individual address can be assigned. Possible values: - `0` - Customer - Assign address directly to a specific customer account. - `1` - Department - Assign address to a department or organizational unit. - `2` - AddressBook - Assign address to an address book for shared access.

Type: `integer` enum: `0`, `1`, `2`

### InfigoAssignApiAddressModel

Represents a request to assign a specific address to an entity such as a customer, order, or address book.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Id` | `integer` |  |  | The ID of the entity (e.g., customer ID, order ID, address book ID) to which the address will be assigned. |
| `Address` | [`InfigoApiAddress`](infigo-api-schemas.md#infigoapiaddress) |  | yes | The address details to be assigned to the specified entity. |
| `AssignAddressTo` | [`InfigoAssignAddressToEnum`](infigo-api-schemas.md#infigoassignaddresstoenum) |  |  | Specifies the type of entity this address is being assigned to (e.g., Customer, Order, AddressBook). Possible values: - `0` - Customer - Assign address directly to a specific customer account. - `1` - Department - Assign address to a department or organizational unit. - `2` - AddressBook - Assign address to an address book for shared access. |

### InfigoAttributeCombinationItem

Represents an individual attribute value within a product attribute combination

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `ProductAttributeId` | `integer` |  |  | The ID of the product attribute that is assigned to the group |
| `ProductAttributeValue` | `string` |  | yes | The value for the specified attribute. Should be an existing one, otherwise it will fail. |

### InfigoAttributeControlType

Represents an attribute control type for product attributes Possible values: - `1` - DropdownList - Dropdown list allowing single selection from predefined options - `2` - RadioList - Radio button list allowing single selection from predefined options - `3` - Checkboxes - Checkbox list allowing multiple selections from predefined options - `4` - TextBox - Single-line text input field for free-form text entry - `10` - MultilineTextbox - Multi-line text area for longer free-form text entry - `20` - Datepicker - Date picker control for selecting dates - `30` - FileUpload - File upload control for attaching files to the product - `40` - Info - Informational display only, not an input control - `50` - HtmlSchema - HTML schema attribute for structured data - `60` - System - System attribute used internally, not visible in the storefront - `70` - Number - Numeric input field for entering numbers - `999` - Hidden - Hidden attribute used internally by Catfish extension

Type: `integer` enum: `1`, `2`, `3`, `4`, `10`, `20`, `30`, `40`, `50`, `60`, `70`, `999`

### InfigoAuthentication

Represents authentication credentials and associated account information for API access.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Name` | `string` |  | yes | The name or identifier of the authenticated entity or API consumer. |
| `Id` | `integer` |  |  | The unique identifier for this authentication record. |
| `ApiKey` | `string` |  | yes | The API key used for authenticating requests to the API. |
| `AccountId` | `integer` |  |  | The account ID associated with this authentication. |
| `PortalId` | `integer` |  |  | The portal ID that this authentication is associated with, for multi-portal scenarios. |

### InfigoBackorderMode

Represents a backorder mode for inventory management Possible values: - `0` - NoBackorders - `1` - AllowQtyBelow0 - `2` - AllowQtyBelow0AndNotifyCustomer

Type: `integer` enum: `0`, `1`, `2`

### InfigoBaseApiVariableItem

Base class for variable items containing common properties

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Id` | `integer` |  |  | The unique identifier of the variable item |
| `Name` | `string` |  | yes | The name of the variable item |
| `ContextType` | `integer` |  |  | The context type of the variable item (mirrors VariableItem.ContextType) |
| `Type` | `integer` |  |  | The variable type (mirrors VariableItem.VariableType) |

### InfigoBaseResponseModel_1_UploadMexResponseV2

Generic API response envelope carrying a typed payload alongside the standard success/error status fields.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Data` | [`InfigoUploadMexResponseV2`](infigo-api-schemas.md#infigouploadmexresponsev2) |  | yes | The response payload. |
| `Success` | `boolean` |  |  | Indicates whether the operation succeeded. |
| `Errors` | `string`[] |  | yes | Error messages describing why the operation failed. Empty on success. |
| `Message` | `string` |  | yes | An optional message describing the outcome of the operation. |

### InfigoBatchDataType

Format of data used in batch job operations Possible values: - `0` - Json - Data is provided as a JSON string - `1` - FileName - Data is provided as a file path reference

Type: `integer` enum: `0`, `1`

### InfigoBatchEnqueueJob

Individual batch job definition containing type, data format, and payload.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Type` | [`InfigoBatchJobType`](infigo-api-schemas.md#infigobatchjobtype) | yes |  | The type of batch job to execute (e.g., output generation, data export). Possible values: - `0` - UpdateStockQuantity - Update stock quantity for products in bulk - `1` - UpdateOrder - Update order in batch. |
| `DataType` | [`InfigoBatchDataType`](infigo-api-schemas.md#infigobatchdatatype) | yes |  | The format of the payload data. Possible values: - `0` - Json - Data is provided as a JSON string - `1` - FileName - Data is provided as a file path reference |
| `PayLoad` | `object` | yes | yes | The job-specific payload containing parameters for job execution. Structure varies based on the job Type. |

### InfigoBatchJobCallbackItem

Individual job item within a batch job callback

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `BatchJobItemStatus` | `string` |  | yes | The status of this individual batch job item |
| `Type` | `string` |  | yes | The type of batch job operation |
| `PayLoad` | `object` |  |  | The payload data for this job item |
| `ErrorMessage` | `string` |  | yes | Error message if this job item failed, null otherwise |

### InfigoBatchJobCallbackModel

Callback model containing batch job status and results

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `BatchId` | `string` |  | yes | The unique identifier of the batch job |
| `Status` | `string` |  | yes | The current status of the batch job |
| `ErrorMessage` | `string` |  | yes | Error message if the batch job failed, null otherwise |
| `Jobs` | [`InfigoBatchJobCallbackItem`](infigo-api-schemas.md#infigobatchjobcallbackitem)[] |  | yes | List of individual job items in this batch |

### InfigoBatchJobItemCountsModel

Counts of batch job items grouped by status.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Total` | `integer` |  |  | Total number of batch job items. |
| `Finished` | `integer` |  |  | Number of batch job items that have finished successfully. |
| `Failed` | `integer` |  |  | Number of batch job items that have failed. |
| `Pending` | `integer` |  |  | Number of batch job items that are pending processing. |

### InfigoBatchJobItemInfo

Information about a batch job item including its status

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `JobId` | `integer` |  |  | The unique identifier of the batch job item |
| `Status` | [`InfigoBatchJobItemStatusEnumString`](infigo-api-schemas.md#infigobatchjobitemstatusenumstring) |  |  | The current status of the batch job item Possible values: - `Pending` - Item is waiting to be processed - `Failed` - Item processing failed with an error - `Finished` - Item has been successfully processed |
| `Type` | `string` |  | yes | The type of batch job operation being performed. |
| `ErrorMessage` | `string` |  | yes | Error message if the job item failed, null otherwise |
| `Payload` | `object` |  |  | The payload data associated with the batch job item. |

### InfigoBatchJobItemsInfoModel

Response model containing batch job processing results. Includes status information for each job item and any error messages.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Status` | [`InfigoBatchJobStatusEnumString`](infigo-api-schemas.md#infigobatchjobstatusenumstring) |  |  | The overall status of the batch job. Possible values: - `Queued` - Job is queued and waiting to be processed. - `Processing` - Job is currently being processed. - `Finished` - Job has completed successfully. - `Failed` - Job has failed during processing. - `PartiallyFinished` - Job has partially completed with some failures. |
| `ErrorMessage` | `string` |  | yes | Error message if the batch processing failed. Null if processing was successful. |
| `Counts` | [`InfigoBatchJobItemCountsModel`](infigo-api-schemas.md#infigobatchjobitemcountsmodel) |  | yes | Counts of batch job items grouped by status. |
| `PageIndex` | `integer` |  |  | Zero-based index of the current page of results. |
| `PageSize` | `integer` |  |  | Number of items per page. |
| `TotalPages` | `integer` |  |  | Total number of pages. |
| `TotalCount` | `integer` |  |  | Total number of batch job items. |
| `BatchJobItems` | [`InfigoBatchJobItemInfo`](infigo-api-schemas.md#infigobatchjobiteminfo)[] |  | yes | List of batch job items with their current processing status and results. |

### InfigoBatchJobItemStatusEnum

Status of a batch job item indicating its processing state Possible values: - `5` - Pending - Item is waiting to be processed - `10` - Failed - Item processing failed with an error - `15` - Finished - Item has been successfully processed

Type: `integer` enum: `5`, `10`, `15`

### InfigoBatchJobItemStatusEnumString

Status of a batch job item indicating its processing state Possible values: - `Pending` - Item is waiting to be processed - `Failed` - Item processing failed with an error - `Finished` - Item has been successfully processed

Type: `string` enum: `Pending`, `Failed`, `Finished`

### InfigoBatchJobStatusEnumString

Batch job processing status. Possible values: - `Queued` - Job is queued and waiting to be processed. - `Processing` - Job is currently being processed. - `Finished` - Job has completed successfully. - `Failed` - Job has failed during processing. - `PartiallyFinished` - Job has partially completed with some failures.

Type: `string` enum: `Queued`, `Processing`, `Finished`, `Failed`, `PartiallyFinished`

### InfigoBatchJobType

Type of batch job operation to be performed Possible values: - `0` - UpdateStockQuantity - Update stock quantity for products in bulk - `1` - UpdateOrder - Update order in batch.

Type: `integer` enum: `0`, `1`

### InfigoBudgetAdjustmentRequest

A single budget adjustment for one customer.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `CustomerId` | `string` |  | yes | Customer identifier. Resolved by Id, Guid, Username, or Email. |
| `Amount` | `number(decimal)` | yes | yes | Positive budget amount to apply, interpreted according to the top-up mode. Required. |
| `TopUpMode` | [`InfigoBudgetTopUpMode`](infigo-api-schemas.md#infigobudgettopupmode) | yes |  | How the amount is applied to the current budget. Required. Possible values: - `0` - TopUpOnly - Add the amount on top of the current budget every time. - `1` - TopUpTo - Raise the budget up to the amount if the current available total is below it; never removes existing budget. - `2` - TopUpStrict - Set the budget to exactly the amount, removing any excess. |
| `SendEmails` | `boolean` |  | yes | When true, sends the budget-applied notification email to the customer. |

### InfigoBudgetAdjustmentResponse

Per-item results for a budget adjustment request.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Results` | [`InfigoBudgetAdjustmentResult`](infigo-api-schemas.md#infigobudgetadjustmentresult)[] |  | yes | One result per submitted adjustment, in request order. |

### InfigoBudgetAdjustmentResult

Outcome of a single budget adjustment within a batch.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `CustomerId` | `string` |  | yes | The customer identifier supplied in the request. |
| `Success` | `boolean` |  |  | True when the adjustment was applied successfully. |
| `Message` | `string` |  | yes | The adjustment message, or the failure reason when Success is false. |

### InfigoBudgetTopUpMode

Controls how the supplied amount is applied to the customer's current budget. Possible values: - `0` - TopUpOnly - Add the amount on top of the current budget every time. - `1` - TopUpTo - Raise the budget up to the amount if the current available total is below it; never removes existing budget. - `2` - TopUpStrict - Set the budget to exactly the amount, removing any excess.

Type: `integer` enum: `0`, `1`, `2`

### InfigoBundlesModel

Configuration model for a storefront feature bundle. Bundles define specific functionality and settings that can be applied to a storefront during creation or update.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Name` | `string` | yes | yes | The unique name identifier of the bundle to apply. Common bundles include integration modules, workflow configurations, and feature sets. |
| `Options` | `object` |  | yes | Basic configuration options for the bundle. The structure varies by bundle type. Consult bundle-specific documentation for available options. |
| `AdvancedOptions` | `object` |  | yes | Advanced configuration options for the bundle. If not specified, default advanced settings will be applied based on the bundle type. The structure varies by bundle type. |

### InfigoCapabilityCategory

Categories of system capabilities that can be queried for status. Possible values: - `0` - MisPlugin - MIS plugin capability; checks MIS integration configuration and status.

Type: `integer` enum: `0`

### InfigoCapabilityResponse

Response model containing a capability setting value. Returns the name-value pair for a specific configuration setting.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `SettingName` | `string` |  | yes | The name/key of the capability setting. |
| `SettingValue` | `string` |  | yes | The current value of the capability setting. Value format depends on the setting type (string, boolean, number, JSON). |

### InfigoCategoryInfo

Response model containing detailed information about a product category. Returned by the CategoryDetails endpoint.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Id` | `integer` |  |  | The unique identifier of the category. Use this ID when assigning products to categories or creating sub-categories. |
| `Name` | `string` |  | yes | The display name of the category as shown in the storefront navigation and admin panel. |
| `Description` | `string` |  | yes | The HTML description of the category, typically displayed on the category landing page in the storefront. |
| `ThumbnailUrl` | `string` |  | yes | URL to the category's thumbnail image, sized according to the thumbnailSize parameter or system default. Used for category listings and navigation menus. |
| `PreviewUrl` | `string` |  | yes | URL to the category's preview/full-size image, sized according to the previewSize parameter or system default. Used for category detail pages and banners. |
| `ProductIds` | `integer`[] |  | yes | Array of product IDs that belong directly to this category. Does not include products in sub-categories. Use these IDs with the ProductDetails endpoint to retrieve full product information. |
| `SubCategoryIds` | `integer`[] |  | yes | Array of sub-category IDs that are direct children of this category. Use these IDs with the CategoryDetails endpoint to navigate the category hierarchy. |
| `MisConfigurations` | [`InfigoApiMisConfig`](infigo-api-schemas.md#infigoapimisconfig)[] |  | yes | This will include the reference/link between this entity and an external system, with management handled by a MIS Plugin. |

### InfigoCheckoutAttribute

Represents a checkout attribute configured for the store and selected during order checkout. Checkout attributes capture additional order-level information like gift options, delivery instructions, etc.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Id` | `integer` |  |  | The unique identifier of the checkout attribute definition. |
| `Name` | `string` |  | yes | The display name of the checkout attribute as shown to customers. |
| `MisConfigurations` | [`InfigoApiMisConfig`](infigo-api-schemas.md#infigoapimisconfig)[] |  | yes | MIS configuration mappings for this checkout attribute for external system integration. |
| `Values` | [`InfigoCheckoutAttributeValue`](infigo-api-schemas.md#infigocheckoutattributevalue)[] |  | yes | The values selected for this checkout attribute in the order. |
| `PriceAdjustment` | `number(decimal)` |  | yes | The price adjustment added to the order by this checkout attribute's pricing script, in the order currency. Zero when the attribute added no charge. |

### InfigoCheckoutAttributeValue

Represents a selected value for a checkout attribute in an order.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Id` | `string` |  | yes | The unique identifier of the checkout attribute value. |
| `Content` | `string` |  | yes | The content/value of the checkout attribute as entered or selected by the customer. |
| `MisConfigurations` | [`InfigoApiMisConfig`](infigo-api-schemas.md#infigoapimisconfig)[] |  | yes | MIS configuration mappings for this checkout attribute value for external system integration. |

### InfigoCheckStatusCapabilityRequest

Request model for checking the status and configuration of a specific capability. Used to verify feature availability and retrieve capability-specific settings.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Category` | [`InfigoCapabilityCategory`](infigo-api-schemas.md#infigocapabilitycategory) | yes |  | The capability category to check. Determines which type of capability configuration will be queried (e.g., MIS integration, payment, shipping). Possible values: - `0` - MisPlugin - MIS plugin capability; checks MIS integration configuration and status. |
| `Context` | [`InfigoMisCapabilityModel`](infigo-api-schemas.md#infigomiscapabilitymodel) | yes | yes | The capability-specific context data required for the status check. Structure varies based on the Category. For MIS capabilities, use MisCapabilityModel structure. |

### InfigoContextInfo

Context information containing any errors, warnings, or messages from the operation.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `ErrorList` | [`InfigoIApiError`](infigo-api-schemas.md#infigoiapierror)[] |  | yes | List of errors that occurred during the operation. Each error contains a message and location information. |

### InfigoCreateCategoryRequest

Request model for creating a new category in the product catalog. Categories organize products into a hierarchical structure for easier navigation and filtering.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Name` | `string` | yes | yes | The display name for the category. This name appears in the storefront navigation, admin panel, and can be used in breadcrumbs. Should be concise and descriptive of the products it will contain. Example: 'Business Cards', 'Marketing Materials', 'Apparel'. |
| `Description` | `string` |  | yes | Detailed description of the category's contents and purpose. This text may be displayed on the category page in the storefront and helps customers understand what products they'll find. Supports HTML formatting in most themes. Leave empty if no description is needed. |
| `ParentCategoryId` | `integer` |  | yes | The ID of the parent category to create this category under. When specified, the new category becomes a sub-category, creating a hierarchical structure (e.g., 'Print Products' > 'Business Cards'). Leave null or omit to create a root-level category. Use CategoryList endpoint to find available parent category IDs. |

### InfigoCreateOrUpdateCustomerApiResponse

Response returned by Create or update customer: the standard API response wrapper plus the id of the saved customer.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `CustomerId` | `integer` |  |  | The numeric id of the created or updated customer. |
| `Success` | `boolean` |  |  | Indicates whether the operation completed successfully. When false, check ContextInfo.ErrorList for error details. |
| `Code` | `string` |  | yes | A response code identifying the result type (e.g., 'OK', 'CREATED', 'ERROR'). |
| `ContextInfo` | [`InfigoContextInfo`](infigo-api-schemas.md#infigocontextinfo) |  | yes | Context information containing any errors, warnings, or messages from the operation. |
| `HelpUrl` | `string` |  | yes | URL to documentation or help resources for troubleshooting issues with this endpoint. |
| `Message` | `string` |  | yes | A human-readable message describing the result of the operation. |

### InfigoCreateProductGroupRequest

Request model for creating a new product group. Inherits all configuration properties from BaseProductGroupRequest including name, pricing, attributes, and availability settings.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `AdminComment` | `string` |  | yes | Internal administrative notes for this product group. Not visible to customers. |
| `Name` | `string` |  | yes | The name for the group. |
| `AvailableStartDateTimeUtc` | `string(date-time)` |  | yes | Indicated the start of the products availability. Provide value in UTC, as it will be converted in storefront timezone |
| `AvailableEndDateTimeUtc` | `string(date-time)` |  | yes | Indicated the end of the products availability. Provide value in UTC, as it will be converted in storefront timezone |
| `DefaultBasketQuantity` | `integer` |  | yes | The default quantity pre-filled in the basket when adding products from this group. |
| `MinimumBasketQuantity` | `integer` |  | yes | The minimum order quantity allowed for products in this group. |
| `MaximumBasketQuantity` | `integer` |  | yes | The maximum order quantity allowed for products in this group. |
| `OrderPackQuantity` | `integer` |  | yes | Indicates the quantity for packing depending on QuantitySelectorMode. |
| `QuantitySelectorMode` | [`InfigoApiQuantitySelectorMode`](infigo-api-schemas.md#infigoapiquantityselectormode) |  |  | Indicates the unit for packing. Possible values: - `0` - Units - Select quantity as individual units (1, 2, 3, etc.). - `1` - Packs - Select quantity as packs; each pack contains OrderPackQuantity units. |
| `Price` | `number(decimal)` |  | yes | The price products in a group will inherit. |
| `OrderProcessingFee` | `number(decimal)` |  | yes | Order fee products in the group will inherit, charged once per order. When several products define one, only the highest is applied. Interpreted according to OrderProcessingFeeType. Leave null to keep the current value (0 on create). |
| `OrderProcessingFeeType` | [`InfigoApiOrderProcessingFeeType`](infigo-api-schemas.md#infigoapiorderprocessingfeetype) |  |  | How OrderProcessingFee is calculated: a fixed amount, a percentage of the order subtotal, or a percentage of the order total. Leave null to keep the current value (Absolute on create). Possible values: - `0` - Absolute - Fixed amount in the store currency. - `1` - Percent - Percentage of the order subtotal. - `2` - PercentOfOrderTotal - Percentage of the order total, excluding the order fee itself. |
| `OrderLineHandlingFee` | `number(decimal)` |  | yes | Job fee products in the group will inherit, charged once for each order line. Leave null to keep the current value (0 on create). |
| `ProductHandlingFee` | `number(decimal)` |  | yes | Product fee products in the group will inherit, charged once per order for each distinct product. Leave null to keep the current value (0 on create). |
| `HasQuantityBasedPricing` | `boolean` |  | yes | Indicated whether the products in the group will have quantity based pricing. |
| `ShowOrderlineTotal` | `boolean` |  |  | Indicated whether the products in the group will have show tier prices per orderline. |
| `TierPrices` | [`InfigoApiTierPrice`](infigo-api-schemas.md#infigoapitierprice)[] |  | yes | A list of tier prices to provide when HasQuantityBasedPricing is enabled. |
| `ProductAttributes` | [`InfigoProductGroupAttributeRequest`](infigo-api-schemas.md#infigoproductgroupattributerequest)[] |  | yes | A list of group attributes to assign to group. An empty list will delete the assigned attributes values. |
| `AttributeCombinations` | [`InfigoProductAttributeCombinationRequest`](infigo-api-schemas.md#infigoproductattributecombinationrequest)[] |  | yes | A list of group attributes combinations out of assigned attributes to the group. An empty list will delete the assigned attributes values. |
| `MisConfigurations` | [`InfigoApiMisConfig`](infigo-api-schemas.md#infigoapimisconfig)[] |  | yes | This will include the reference/link between this entity and an external system, with management handled by a MIS Plugin. |

### InfigoCreateProductInfoV2

Represents the response information after creating a product in API version 2

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Id` | `integer` |  |  | The unique identifier of the newly created product |
| `Success` | `boolean` |  |  | Indicates whether the operation succeeded. |
| `Errors` | `string`[] |  | yes | Error messages describing why the operation failed. Empty on success. |
| `Message` | `string` |  | yes | An optional message describing the outcome of the operation. |

### InfigoCreateProductRequest

Request model for creating a new product in the catalog. Extends BaseCreateProductRequest with tier pricing and product attributes.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `TierPrices` | [`InfigoApiBaseTierPrice`](infigo-api-schemas.md#infigoapibasetierprice)[] |  | yes | List of tier pricing rules for quantity-based discounts. Tier prices allow you to offer reduced prices when customers order larger quantities (e.g., 10% off for 100+ units, 20% off for 500+ units). Leave empty if no volume discounts apply. Tiers should be ordered by quantity ascending. |
| `ProductAttributes` | [`InfigoProductAttributeRequest`](infigo-api-schemas.md#infigoproductattributerequest)[] |  | yes | List of product attributes to configure for this product. Product attributes define customizable options that customers can select (e.g., size, color, paper type, finishing options). Each attribute can have multiple values with optional price adjustments. When provided, replaces any existing attribute configuration. |
| `Name` | `string` | yes | yes | The display name of the product shown in the storefront, search results, and order confirmations. Should be clear and descriptive. Maximum recommended length is 200 characters for optimal display across all themes. |
| `IsShippingEnabled` | `boolean` |  | yes | Indicates whether the product requires shipping. Set to true for physical products that need delivery, false for digital products, downloads, or services. When enabled, shipping calculations apply during checkout. Default is false. |
| `CreateFromProductId` | `integer` |  | yes | ID of an existing product to copy properties from. When specified, the new product inherits settings, attributes, and configurations from the source product, reducing setup time for similar products. Properties explicitly set in this request will override the copied values. |
| `MinimumBasketQuantity` | `integer` |  | yes | Minimum quantity that must be ordered. Prevents orders below this threshold - useful for products with minimum production runs or bulk-only items. When set, customers cannot add fewer items to their basket. Leave null for no minimum restriction. |
| `DefaultBasketQuantity` | `integer` |  | yes | Default quantity pre-filled in the quantity selector when customers view the product. Use to suggest common order quantities and streamline the purchasing process. Should be between MinimumBasketQuantity and MaximumBasketQuantity if those are set. |
| `MaximumBasketQuantity` | `integer` |  | yes | Maximum quantity that can be ordered in a single order. Useful for limiting orders due to production capacity, promotional restrictions, or inventory constraints. Leave null for no maximum restriction. |
| `OrderPackQuantity` | `integer` |  | yes | Quantity increment for ordering (pack size). When set, customers can only order in multiples of this value (e.g., if set to 50, customers can order 50, 100, 150, etc.). Useful for products sold in packs or bundles. |
| `Price` | `number(decimal)` |  | yes | Base price of the product in the store's default currency. This is the starting price before any tier pricing, attribute adjustments, or discounts are applied. For variable products, this typically represents the minimum configuration price. |
| `QuantitySelectorMode` | [`InfigoApiQuantitySelectorMode`](infigo-api-schemas.md#infigoapiquantityselectormode) |  |  | Controls how customers select quantity on the product page. Options include dropdown, text input, or predefined quantity buttons. The optimal mode depends on your product's typical order quantities and customer ordering patterns. Possible values: - `0` - Units - Select quantity as individual units (1, 2, 3, etc.). - `1` - Packs - Select quantity as packs; each pack contains OrderPackQuantity units. |
| `Description` | `string` |  | yes | Short description of the product, typically displayed in product listings and search results. Keep concise (1-2 sentences) to encourage click-through to the full product page. Supports HTML formatting. |
| `FullDescription` | `string` |  | yes | Detailed product description displayed on the product detail page. Use this for comprehensive product information, specifications, features, and benefits. Supports full HTML formatting including images, tables, and embedded media. |
| `Tags` | `string`[] |  | yes | Array of tag names to associate with the product. Tags enable customers to find products through tag-based navigation and improve search discoverability. Tags that don't exist will be created automatically. Example: ['eco-friendly', 'premium', 'bestseller']. |
| `CategoryIds` | `integer`[] |  | yes | Array of category IDs to assign the product to. A product can belong to multiple categories for cross-listing. At least one category is recommended for the product to appear in storefront navigation. Use the CategoryList endpoint to find available category IDs. |
| `ProductGroupId` | `integer` |  | yes | Links the product to a product group for grouped product management. Product groups allow coordinated pricing, inventory, and promotional rules across related products. Leave null if the product is not part of a group. |
| `SKU` | `string` |  | yes | Stock Keeping Unit - a unique identifier for inventory tracking and external system integration. Must be unique across all products if provided. Used by the SearchProductsBySKU and UpdateStockBySku endpoints. Typically follows your organization's SKU naming convention (e.g., 'BC-GLOSS-500'). |

### InfigoCreateProductRequestV2

Base request model for product creation containing common properties for new product setup.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Published` | `boolean` |  | yes | Indicates whether the product is published and visible to customers. When true, the product appears in the catalog and can be purchased. When false, the product is hidden from customers but remains accessible to administrators. When null, uses the system default (typically published). |
| `AvailableStartDateTimeUtc` | `string(date-time)` |  | yes | Start date and time (in UTC) when the product becomes available for purchase. Before this date, the product will not be visible or purchasable by customers. Use for scheduled product launches or time-limited availability. Leave null for immediate availability. |
| `AvailableEndDateTimeUtc` | `string(date-time)` |  | yes | End date and time (in UTC) when the product is no longer available for purchase. After this date, the product becomes unavailable to customers. Use for seasonal products, limited-time offers, or products being phased out. Leave null for indefinite availability. |
| `SkipProductDetails` | `boolean` |  |  | When true, skips generating or displaying detailed product information pages. Useful for simple products that don't require extensive descriptions or when product details are managed externally. The product may still be orderable through other interfaces like quick order forms. |
| `HasQuantityBasedPricing` | `boolean` |  |  | Indicates whether this product uses quantity-based pricing (volume discounts). When true, different price tiers apply based on order quantity, specified in the TierPrices collection. Enables bulk discount structures where unit price decreases as quantity increases. |
| `ShowOrderlineTotal` | `boolean` |  |  | Controls whether the order line total is displayed to customers during checkout and on order confirmation. When true, shows the extended price (unit price × quantity) for each line item. When false, only shows unit pricing, useful for certain pricing models or customer agreements. |
| `UseMultiTierSpread` | `boolean` |  | yes | When true, applies the multi-tier spread pricing model, distributing tier prices across quantity bands rather than charging a single tier price for the entire order quantity. Leave null to use the system default. |
| `UseInterpolationForTierPricing` | `boolean` |  | yes | When true, interpolates prices between defined tier thresholds so quantities that fall between tiers receive a calculated price rather than the nearest tier price. Leave null to use the system default. |
| `ShareTiersOnCart` | [`InfigoShareTiersEnum`](infigo-api-schemas.md#infigosharetiersenum) |  |  | Controls how quantity-based tier pricing is shared across multiple cart lines of this product, determining whether quantities are aggregated to qualify for higher discount tiers. Possible values: - `0` - NoShare - `1` - SameProducts - `2` - SameProductsAndAttributes - `3` - SameProductsAndSelectedAttributes |
| `AdminComment` | `string` |  | yes | Internal administrative notes about this product. Visible only to administrators and not shown to customers. Use for tracking product status, special handling instructions, or internal documentation. |
| `MisConfigurations` | [`InfigoApiMisConfig`](infigo-api-schemas.md#infigoapimisconfig)[] |  | yes | Management Information System (MIS) configurations that integrate this product with external production or fulfillment systems. Each configuration defines how the product maps to external systems for order processing, inventory management, or production workflows. Required for products that need MIS integration for fulfillment. |
| `SpecificationAttributes` | [`InfigoSpecificationAttributeRequest`](infigo-api-schemas.md#infigospecificationattributerequest)[] |  | yes | Product specifications and technical attributes displayed on the product detail page. These are informational attributes (e.g., dimensions, material, color) that describe the product but don't affect pricing or inventory. Different from ProductAttributes which are customer-selectable options. |
| `TierPrices` | [`InfigoApiTierPrice`](infigo-api-schemas.md#infigoapitierprice)[] |  | yes | Volume-based pricing tiers that offer discounts for larger quantity purchases. Each tier defines a quantity threshold and corresponding price. When HasQuantityBasedPricing is true, the system applies the appropriate tier price based on order quantity. Tiers should be ordered from lowest to highest quantity. |
| `ProductAttributes` | [`InfigoProductAttributeRequestV2`](infigo-api-schemas.md#infigoproductattributerequestv2)[] |  | yes | Customer-selectable product attributes that define product variations and options (e.g., size, color, finish, custom text). Each attribute can have multiple values, may affect pricing, and can be required or optional. Used to create configurable products with multiple variants. |
| `AttributeCombinations` | [`InfigoProductAttributeCombinationRequest`](infigo-api-schemas.md#infigoproductattributecombinationrequest)[] |  | yes | Specific combinations of product attributes that define distinct product variants with their own SKU, price, and inventory. Each combination represents a unique variant (e.g., 'Red-Large', 'Blue-Small') with its own stock keeping and pricing rules. Used for products with multiple attributes that create distinct purchasable variants. |
| `ProductType` | [`InfigoProductType`](infigo-api-schemas.md#infigoproducttype) |  |  | The product creation strategy to use (e.g., Nop, Dynamic, MultiPart). Determines which product factory builds the product. Possible values: - `0` - Nop - `1` - Infigo - `2` - MultiPart - `3` - Dynamic - `5` - Custom - `6` - Symphony - `7` - PdfStatic |
| `PricingScript` | [`InfigoPricingScriptRequest`](infigo-api-schemas.md#infigopricingscriptrequest) |  | yes | Optional pricing script to attach to the product during creation. |
| `ManageInventoryMethod` | [`InfigoManageInventoryMethod`](infigo-api-schemas.md#infigomanageinventorymethod) |  |  | Determines how inventory is tracked for the product (for example not tracked, tracked by product, or tracked by attribute combination), controlling whether stock levels are decremented when the product is purchased. Possible values: - `0` - DontManageStock - `1` - ManageStock - `2` - ManageStockByAttributes |
| `StockValue` | `integer` |  | yes | The current quantity of the product in stock. Used when inventory is tracked by product to determine availability and to trigger low-stock or out-of-stock handling. |
| `DisplayStockAvailability` | `boolean` |  | yes | When true, displays the product's stock availability status (in stock or out of stock) to customers on the product page. |
| `DisplayStockQuantity` | `boolean` |  | yes | When true, displays the exact remaining stock quantity to customers rather than only an in-stock/out-of-stock indicator. |
| `MinStockQuantity` | `integer` |  | yes | The minimum stock quantity at which low-stock handling is triggered. When stock falls to or below this value, the action configured in LowStockActivity is applied. |
| `LowStockActivity` | [`InfigoLowStockActivity`](infigo-api-schemas.md#infigolowstockactivity) |  |  | Determines the action taken when stock reaches the minimum quantity, such as doing nothing, disabling the buy button, or unpublishing the product. Possible values: - `0` - Nothing - Take no action when stock runs low. - `1` - EnableOrDisableBuyButton - Enable or disable the buy button based on stock availability. - `2` - PublishOrUnpublish - Publish or unpublish the product based on stock availability. - `3` - OnlyDisableBuyButton - Disable the buy button when stock runs low. - `4` - OnlyUnpublish - Unpublish the product when stock runs low. |
| `NotifyAdminForQuantityBelow` | `integer` |  | yes | The stock quantity threshold below which an administrator notification is sent, alerting staff to replenish inventory. |
| `BackorderMode` | [`InfigoBackorderMode`](infigo-api-schemas.md#infigobackordermode) |  |  | Controls backorder behaviour when the product is out of stock, for example disallowing backorders, allowing them, or allowing them with customer notification. Possible values: - `0` - NoBackorders - `1` - AllowQtyBelow0 - `2` - AllowQtyBelow0AndNotifyCustomer |
| `AllowBackInStockSubscriptions` | `boolean` |  | yes | When true, allows customers to subscribe to be notified when an out-of-stock product becomes available again. |
| `OldPrice` | `number(decimal)` |  | yes | The product's former or recommended retail price, displayed alongside the current price to indicate a discount or saving. |
| `ProductCost` | `number(decimal)` |  | yes | The internal cost of the product to the merchant. Used for margin and profit reporting and is not shown to customers. |
| `OrderProcessingFee` | `number(decimal)` |  | yes | Order fee charged once per order when this product is in the cart. When several products define one, only the highest is applied. Interpreted according to OrderProcessingFeeType. Applied only when per-product fees are enabled in the order settings. |
| `OrderProcessingFeeType` | [`InfigoApiOrderProcessingFeeType`](infigo-api-schemas.md#infigoapiorderprocessingfeetype) |  |  | How OrderProcessingFee is calculated: a fixed amount, a percentage of the order subtotal, or a percentage of the order total. Possible values: - `0` - Absolute - Fixed amount in the store currency. - `1` - Percent - Percentage of the order subtotal. - `2` - PercentOfOrderTotal - Percentage of the order total, excluding the order fee itself. |
| `OrderLineHandlingFee` | `number(decimal)` |  | yes | Job fee charged once for each order line of this product. Applied only when per-product fees are enabled in the order settings. |
| `ProductHandlingFee` | `number(decimal)` |  | yes | Product fee charged once per order for this product, however many lines it occupies. Applied only when per-product fees are enabled in the order settings. |
| `SpecialPrice` | `number(decimal)` |  | yes | A promotional price that overrides the normal price for a limited period defined by SpecialPriceStartDateTimeUtc and SpecialPriceEndDateTimeUtc. |
| `SpecialPriceStartDateTimeUtc` | `string(date-time)` |  | yes | Start date and time (in UTC) from which the SpecialPrice becomes effective. Leave null to apply the special price immediately. |
| `SpecialPriceEndDateTimeUtc` | `string(date-time)` |  | yes | End date and time (in UTC) after which the SpecialPrice no longer applies and the product reverts to its normal price. Leave null for an indefinite special price. |
| `CallForPrice` | `boolean` |  | yes | When true, hides the product price and prompts customers to contact the merchant for pricing instead of purchasing directly. |
| `CustomerEntersPrice` | `boolean` |  | yes | When true, allows the customer to enter their own price for the product (for example donations or pay-what-you-want items), constrained by the minimum and maximum entered price values. |
| `MinimumCustomerEnteredPrice` | `number(decimal)` |  | yes | The lowest price a customer may enter when CustomerEntersPrice is enabled. |
| `MaximumCustomerEnteredPrice` | `number(decimal)` |  | yes | The highest price a customer may enter when CustomerEntersPrice is enabled. |
| `DisableBuyButton` | `boolean` |  | yes | When true, hides or disables the Add to Cart / Buy button, preventing direct purchase of the product. |
| `DisableWishlistButton` | `boolean` |  | yes | When true, hides or disables the Add to Wishlist button for the product. |
| `RequiresQuote` | `boolean` |  | yes | When true, the product cannot be purchased directly and instead requires the customer to request a quote. |
| `IsFreeShipping` | `boolean` |  | yes | When true, the product ships free of charge and is excluded from shipping cost calculations. |
| `AdditionalShippingCharge` | `number(decimal)` |  | yes | An extra shipping charge applied specifically to this product, added on top of the standard shipping cost. |
| `AdditionalShippingChargeType` | [`InfigoAdditionalShippingChargeType`](infigo-api-schemas.md#infigoadditionalshippingchargetype) |  |  | Determines how the AdditionalShippingCharge is applied, for example a flat charge per order line or a charge multiplied by quantity. Possible values: - `0` - PerUnit - Apply the additional shipping charge per unit (multiplied by quantity). - `1` - PerOrderLine - Apply the additional shipping charge once per order line regardless of quantity. |
| `Weight` | `number(decimal)` |  | yes | The shipping weight of the product, used for weight-based shipping rate calculations. |
| `Length` | `number(decimal)` |  | yes | The length dimension of the product, used for dimensional shipping calculations and packaging. |
| `Width` | `number(decimal)` |  | yes | The width dimension of the product, used for dimensional shipping calculations and packaging. |
| `Height` | `number(decimal)` |  | yes | The height dimension of the product, used for dimensional shipping calculations and packaging. |
| `IsTaxExempt` | `boolean` |  | yes | When true, the product is exempt from tax and no tax is applied during checkout. |
| `TaxCategoryIds` | `integer`[] |  | yes | The identifiers of the tax categories assigned to the product, determining which tax rules and rates apply. |
| `DisplayOrder` | `integer` |  | yes | Controls the sort position of the product within listings; lower values appear first. |
| `EnableDeliveryCountdown` | `boolean` |  | yes | When true, displays a delivery countdown timer indicating the cut-off time for next-day or expedited dispatch. |
| `IsDownload` | `boolean` |  | yes | When true, the product is a downloadable item delivered electronically rather than physically shipped. |
| `UnlimitedDownloads` | `boolean` |  | yes | When true, allows the customer to download the product an unlimited number of times. When false, the MaxNumberOfDownloads limit applies. |
| `MaxNumberOfDownloads` | `integer` |  | yes | The maximum number of times a customer may download the product when UnlimitedDownloads is false. |
| `DownloadExpirationDays` | `integer` |  | yes | The number of days after purchase during which the download remains available to the customer. Leave null for no expiration. |
| `DownloadActivationType` | [`InfigoDownloadActivationType`](infigo-api-schemas.md#infigodownloadactivationtype) |  |  | Determines when a downloadable product becomes available, for example immediately after purchase or only after the order is marked complete. Possible values: - `1` - WhenOrderIsPaid - Activate the download once the order has been paid. - `10` - Manually - Activate the download manually by an administrator. |
| `HasSampleDownload` | `boolean` |  | yes | When true, a free sample download is offered to customers before purchase. |
| `HasUserAgreement` | `boolean` |  | yes | When true, the customer must accept a user agreement (defined by UserAgreementText) before downloading the product. |
| `UserAgreementText` | `string` |  | yes | The text of the user agreement that customers must accept before downloading the product, shown when HasUserAgreement is true. |
| `IsRecurring` | `boolean` |  | yes | When true, the product is a recurring/subscription product billed automatically at the interval defined by the recurring cycle settings. |
| `RecurringCycleLength` | `integer` |  | yes | The length of each recurring billing cycle, expressed in the unit defined by RecurringCyclePeriod. |
| `RecurringCyclePeriod` | [`InfigoRecurringProductCyclePeriod`](infigo-api-schemas.md#infigorecurringproductcycleperiod) |  |  | The unit of the recurring billing cycle, for example days, weeks, months, or years. Possible values: - `0` - Days - The recurring cycle is measured in days. - `10` - Weeks - The recurring cycle is measured in weeks. - `20` - Months - The recurring cycle is measured in months. - `30` - Years - The recurring cycle is measured in years. |
| `RecurringTotalCycles` | `integer` |  | yes | The total number of recurring billing cycles before the subscription ends. Use to limit a subscription to a fixed number of payments. |
| `IsGiftCard` | `boolean` |  | yes | When true, the product is a gift card that issues a redeemable balance to the recipient upon purchase. |
| `GiftCardType` | [`InfigoGiftCardType`](infigo-api-schemas.md#infigogiftcardtype) |  |  | Determines the gift card delivery type, for example virtual (emailed to a recipient) or physical (shipped). Possible values: - `0` - Virtual - A virtual gift card delivered electronically. - `1` - Physical - A physical gift card shipped to the customer. |
| `IsPrepayProduct` | `boolean` |  | yes | When true, the product is a prepay item where the customer pays an upfront amount defined by PrepayAmount. |
| `PrepayAmount` | `number(decimal)` |  | yes | The upfront amount the customer prepays when IsPrepayProduct is enabled. |
| `ShowOnHomePage` | `boolean` |  | yes | When true, features the product on the storefront home page. |
| `HomePageProductOrder` | `integer` |  | yes | Controls the sort position of the product among featured products on the home page; lower values appear first. |
| `ShowProductInSearch` | `boolean` |  | yes | When true, includes the product in storefront search results. |
| `AllowToUseProductWhereNotSearchable` | `boolean` |  | yes | When true, allows the product to be used or ordered through direct links and other interfaces even when it is excluded from search. |
| `AllowCustomerReviews` | `boolean` |  | yes | When true, allows customers to submit ratings and reviews for the product. |
| `RequestPriceOnLandingPage` | `boolean` |  | yes | When true, displays a request-a-price option on the product landing page instead of a standard price. |
| `RequiresApproval` | `boolean` |  | yes | When true, orders for this product require administrator approval before they can be processed. |
| `AdditionalDescription` | `string` |  | yes | Supplementary descriptive content for the product, shown in an additional section of the product detail page. |
| `AdditionalTabText` | `string` |  | yes | Content displayed in an additional custom tab on the product detail page. |
| `TeaserDetails` | `string` |  | yes | Short teaser or summary text used in product listings and promotional placements. |
| `SearchTerms` | `string` |  | yes | Custom keywords used to improve the discoverability of the product in search. Separate terms with commas or spaces. |
| `EmbedVideoCode` | `string` |  | yes | HTML or embed code for a product video displayed on the product detail page. |
| `Preview360` | `string` |  | yes | Configuration or markup for a 360-degree product preview, allowing customers to view the product from all angles. |
| `Name` | `string` | yes | yes | The display name of the product shown in the storefront, search results, and order confirmations. Should be clear and descriptive. Maximum recommended length is 200 characters for optimal display across all themes. |
| `IsShippingEnabled` | `boolean` |  | yes | Indicates whether the product requires shipping. Set to true for physical products that need delivery, false for digital products, downloads, or services. When enabled, shipping calculations apply during checkout. Default is false. |
| `CreateFromProductId` | `integer` |  | yes | ID of an existing product to copy properties from. When specified, the new product inherits settings, attributes, and configurations from the source product, reducing setup time for similar products. Properties explicitly set in this request will override the copied values. |
| `MinimumBasketQuantity` | `integer` |  | yes | Minimum quantity that must be ordered. Prevents orders below this threshold - useful for products with minimum production runs or bulk-only items. When set, customers cannot add fewer items to their basket. Leave null for no minimum restriction. |
| `DefaultBasketQuantity` | `integer` |  | yes | Default quantity pre-filled in the quantity selector when customers view the product. Use to suggest common order quantities and streamline the purchasing process. Should be between MinimumBasketQuantity and MaximumBasketQuantity if those are set. |
| `MaximumBasketQuantity` | `integer` |  | yes | Maximum quantity that can be ordered in a single order. Useful for limiting orders due to production capacity, promotional restrictions, or inventory constraints. Leave null for no maximum restriction. |
| `OrderPackQuantity` | `integer` |  | yes | Quantity increment for ordering (pack size). When set, customers can only order in multiples of this value (e.g., if set to 50, customers can order 50, 100, 150, etc.). Useful for products sold in packs or bundles. |
| `Price` | `number(decimal)` |  | yes | Base price of the product in the store's default currency. This is the starting price before any tier pricing, attribute adjustments, or discounts are applied. For variable products, this typically represents the minimum configuration price. |
| `QuantitySelectorMode` | [`InfigoApiQuantitySelectorMode`](infigo-api-schemas.md#infigoapiquantityselectormode) |  |  | Controls how customers select quantity on the product page. Options include dropdown, text input, or predefined quantity buttons. The optimal mode depends on your product's typical order quantities and customer ordering patterns. Possible values: - `0` - Units - Select quantity as individual units (1, 2, 3, etc.). - `1` - Packs - Select quantity as packs; each pack contains OrderPackQuantity units. |
| `Description` | `string` |  | yes | Short description of the product, typically displayed in product listings and search results. Keep concise (1-2 sentences) to encourage click-through to the full product page. Supports HTML formatting. |
| `FullDescription` | `string` |  | yes | Detailed product description displayed on the product detail page. Use this for comprehensive product information, specifications, features, and benefits. Supports full HTML formatting including images, tables, and embedded media. |
| `Tags` | `string`[] |  | yes | Array of tag names to associate with the product. Tags enable customers to find products through tag-based navigation and improve search discoverability. Tags that don't exist will be created automatically. Example: ['eco-friendly', 'premium', 'bestseller']. |
| `CategoryIds` | `integer`[] |  | yes | Array of category IDs to assign the product to. A product can belong to multiple categories for cross-listing. At least one category is recommended for the product to appear in storefront navigation. Use the CategoryList endpoint to find available category IDs. |
| `ProductGroupId` | `integer` |  | yes | Links the product to a product group for grouped product management. Product groups allow coordinated pricing, inventory, and promotional rules across related products. Leave null if the product is not part of a group. |
| `SKU` | `string` |  | yes | Stock Keeping Unit - a unique identifier for inventory tracking and external system integration. Must be unique across all products if provided. Used by the SearchProductsBySKU and UpdateStockBySku endpoints. Typically follows your organization's SKU naming convention (e.g., 'BC-GLOSS-500'). |

### InfigoCreateQuoteApiResponse

Response returned by Create quote: the standard API response wrapper plus the id(s) of the created quote(s). Exactly one of CatfishQuoteId or CatfishQuoteIds is present. Extra fields are omitted from XML responses.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `CatfishQuoteId` | `integer` |  | yes | The id of the created quote. Present only when a single quote was created (NumberOfClones not set or 0). |
| `CatfishQuoteIds` | `object` |  | yes | The ids of the created quote and its clones: a JSON array of integers, or a JSON-encoded array string on servers with Api:WriteExtraResponseFieldsAsJson off. Present only when clones were requested (NumberOfClones greater than 0). |
| `Success` | `boolean` |  |  | Indicates whether the operation completed successfully. When false, check ContextInfo.ErrorList for error details. |
| `Code` | `string` |  | yes | A response code identifying the result type (e.g., 'OK', 'CREATED', 'ERROR'). |
| `ContextInfo` | [`InfigoContextInfo`](infigo-api-schemas.md#infigocontextinfo) |  | yes | Context information containing any errors, warnings, or messages from the operation. |
| `HelpUrl` | `string` |  | yes | URL to documentation or help resources for troubleshooting issues with this endpoint. |
| `Message` | `string` |  | yes | A human-readable message describing the result of the operation. |

### InfigoCreateStorefrontModel

Request model for creating a new storefront. Includes all required configuration such as name, aliases, and bundles that define the storefront's feature set.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `DefaultAlias` | `string` | yes | yes | The primary URL alias (domain or subdomain) for accessing the storefront. This will be the main entry point for customers. Example: 'shop.example.com'. Additional aliases can be specified in the Aliases property. |
| `Bundles` | [`InfigoBundlesModel`](infigo-api-schemas.md#infigobundlesmodel)[] |  | yes | List of feature bundles to apply to the storefront. Bundles configure specific functionality like payment integrations, editor features, or workflow configurations. If not specified, default bundle configurations will be applied. |
| `Name` | `string` | yes | yes | The unique name for the storefront. This name is used for identification in the admin interface and may appear in URLs. Must be unique across all storefronts. |
| `Description` | `string` |  | yes | A detailed description of the storefront's purpose, target audience, or business context. This is for administrative reference and is not typically displayed to customers. |
| `Aliases` | `string`[] |  | yes | A list of URL aliases (domain names or subdomains) that will route to this storefront. Aliases allow the storefront to be accessed via multiple URLs. Example: ['shop.example.com', 'store.example.com'] |

### InfigoCreateStorefrontModelResult

Response model returned after successfully creating a new storefront. Contains the assigned ID and confirmed name for the new storefront.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Id` | `integer` |  |  | The unique identifier assigned to the newly created storefront. Use this ID for subsequent API calls to manage the storefront. |
| `Name` | `string` |  | yes | The confirmed name of the created storefront. |

### InfigoCSVUploadType

How the uploaded CSV file is used. Possible values: - `0` - UsedInEditor - The CSV is stored as the customer's data source for the editor. - `1` - BatchUpload - The CSV is processed as a batch upload for the customer.

Type: `integer` enum: `0`, `1`

### InfigoCustomerBudgetsResponse

The budgets currently applicable to a customer.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `CustomerId` | `string` |  | yes | The customer identifier supplied in the request. |
| `AvailableTotal` | `number(decimal)` |  |  | The customer's available budget total across all valid budgets (not just the current page). |
| `Budgets` | [`InfigoApiBudget`](infigo-api-schemas.md#infigoapibudget)[] |  | yes | The individual budget entries applicable to the customer, for the current page. |
| `PageIndex` | `integer` |  |  | Zero-based index of the current page. |
| `PerPage` | `integer` |  |  | Number of budget entries per page. |
| `TotalCount` | `integer` |  |  | Total number of budget entries across all pages. |
| `TotalPages` | `integer` |  |  | Total number of pages. |

### InfigoDownloadActivationType

Represents when a downloadable product becomes available to the customer. Possible values: - `1` - WhenOrderIsPaid - Activate the download once the order has been paid. - `10` - Manually - Activate the download manually by an administrator.

Type: `integer` enum: `1`, `10`

### InfigoDuplicateJobRequest

Represents a request to duplicate an existing job for a customer

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `JobId` | `string` |  | yes | Job Id. Supported prefixes: `d` (Dynamic), `m` (MultiPart) |
| `Customer` | `string` |  | yes | Optional Customer identifier. Either customer id, guid, or email/username. If not provided, the original job's customer will be used |
| `AddInBasketStatus` | `boolean` |  | yes | This flag controls whether the in-basket status should be added to the duplicated job. Default is false |

### InfigoError

Represents a specific validation error for a property or field in the API request.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `PropertyName` | `string` |  | yes | The name of the property that failed validation. |
| `ErrorMessage` | `string` |  | yes | The error message describing why the validation failed. |
| `AttemptedValue` | `object` |  | yes | The actual value that was attempted and caused the validation failure. |

### InfigoGenericJobFile

Generic job file reference.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Name` | `string` |  | yes | The name of the generic job file. |
| `Url` | `string` |  | yes | The download URL for the generic job file. |

### InfigoGetStorefrontAdminModel

Extended storefront model for administrative access, including API authentication tokens.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `ApiAuthTokens` | `string`[] |  | yes | List of API authentication tokens associated with this storefront for programmatic access. |
| `AliasDetails` | [`InfigoStorefrontAliasModel`](infigo-api-schemas.md#infigostorefrontaliasmodel)[] |  | yes | Detailed list of storefront bindings (aliases and domains); populated by both the list and single-storefront endpoints. |
| `Id` | `integer` |  |  | The unique identifier of the storefront. |
| `Name` | `string` |  | yes | The display name of the storefront. |
| `StatusId` | [`InfigoStatus`](infigo-api-schemas.md#infigostatus) |  |  | The numeric status code indicating the storefront's current operational state. Possible values: - `1` - Active - Storefront is fully operational and accepting traffic. - `2` - Inactive - Storefront is temporarily inactive but not deleted. - `3` - Disabled - Storefront has been administratively disabled. - `4` - Deleted - Storefront has been soft-deleted and is no longer accessible. - `5` - Test - Storefront is in test mode, typically for staging/QA purposes. - `6` - InitializationPending - Storefront creation is pending initialization. - `7` - Initializing - Storefront is currently being initialized with default data. - `8` - InitializationFailed - Storefront initialization failed and requires attention. |
| `StatusString` | `string` |  | yes | Human-readable status string derived from StatusId (e.g., 'Active', 'Inactive', 'Initializing'). |
| `Aliases` | `string`[] |  | yes | List of URL aliases (domain names) that route to this storefront. |

### InfigoGetStorefrontModel

Response model containing storefront details for the current API token context. Returns basic storefront information including identification, status, and URL aliases.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Id` | `integer` |  |  | The unique identifier of the storefront. |
| `Name` | `string` |  | yes | The display name of the storefront. |
| `StatusId` | [`InfigoStatus`](infigo-api-schemas.md#infigostatus) |  |  | The numeric status code indicating the storefront's current operational state. Possible values: - `1` - Active - Storefront is fully operational and accepting traffic. - `2` - Inactive - Storefront is temporarily inactive but not deleted. - `3` - Disabled - Storefront has been administratively disabled. - `4` - Deleted - Storefront has been soft-deleted and is no longer accessible. - `5` - Test - Storefront is in test mode, typically for staging/QA purposes. - `6` - InitializationPending - Storefront creation is pending initialization. - `7` - Initializing - Storefront is currently being initialized with default data. - `8` - InitializationFailed - Storefront initialization failed and requires attention. |
| `StatusString` | `string` |  | yes | Human-readable status string derived from StatusId (e.g., 'Active', 'Inactive', 'Initializing'). |
| `Aliases` | `string`[] |  | yes | List of URL aliases (domain names) that route to this storefront. |

### InfigoGiftCardType

Represents whether a gift card is delivered virtually or as a physical item. Possible values: - `0` - Virtual - A virtual gift card delivered electronically. - `1` - Physical - A physical gift card shipped to the customer.

Type: `integer` enum: `0`, `1`

### InfigoHotFolder

Represents a hot folder configuration for automated file processing. Hot folders monitor designated locations for incoming files and automatically process them according to configured rules.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Id` | `integer` |  |  | The unique identifier of the hot folder. |
| `AccountId` | `integer` |  |  | The storefront/account ID this hot folder belongs to. |
| `Name` | `string` |  | yes | The display name of the hot folder for identification in the admin interface. |
| `Description` | `string` |  | yes | A detailed description of the hot folder's purpose and processing rules. |
| `Folder` | `string` |  | yes | The file system path or network location being monitored for incoming files. |
| `Enabled` | `boolean` |  |  | Indicates whether the hot folder is actively monitoring for new files. When false, files are not processed. |
| `PrintLocationId` | `integer` |  | yes | The optional print location ID to associate processed jobs with a specific print location. |
| `MisConfigurations` | [`InfigoApiMisConfig`](infigo-api-schemas.md#infigoapimisconfig)[] |  | yes | MIS configuration mappings for integrating hot folder jobs with external MIS systems. |

### InfigoIApiError

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `ErrorMessage` | `string` |  | yes |  |
| `Location` | `string` |  | yes |  |
| `IsBadRequest` | `boolean` |  |  |  |

### InfigoImmediateActionRecordDisplayModel

Represents the display status of an immediate action record being executed in the system. Used to track and report on the progress of real-time operations.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Status` | `string` |  | yes | The current status of the immediate action: Queued, Processing, Finished or Error. |
| `Progress` | `integer` |  |  | The progress percentage of the action execution, ranging from 0 to 100. |
| `CreatedOnUtc` | `string(date-time)` |  |  | The UTC timestamp when the immediate action record was created. |
| `Result` | [`InfigoApiRecordOrderCallbackPayload`](infigo-api-schemas.md#infigoapirecordordercallbackpayload) |  | yes | For a ValidateAndCreate record order, the callback payload once processing has ended; omitted otherwise. |

### InfigoImportHistoricalOrderApiResponse

Response returned by Import historical order: the standard API response wrapper plus the imported (or already existing) order details. Extra fields are omitted from XML responses.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `CatfishOrderId` | `integer` |  | yes | The Catfish id of the imported order, or of the existing order when it was already imported. |
| `AlreadyImported` | `boolean` |  | yes | True when an order with the same ExternalOrderId/OrderGuid already existed (the existing order is returned and no duplicate is created). |
| `OrderGuid` | `string` |  | yes | The GUID of the imported (or existing) order. JSON-encoded (with embedded quotes) on servers with Api:WriteExtraResponseFieldsAsJson off. |
| `Warnings` | `object` |  | yes | Non-blocking warnings (e.g. supplied financial totals that disagree with the values computed from the order lines): a JSON array of strings, or a JSON-encoded array string on servers with Api:WriteExtraResponseFieldsAsJson off. |
| `Success` | `boolean` |  |  | Indicates whether the operation completed successfully. When false, check ContextInfo.ErrorList for error details. |
| `Code` | `string` |  | yes | A response code identifying the result type (e.g., 'OK', 'CREATED', 'ERROR'). |
| `ContextInfo` | [`InfigoContextInfo`](infigo-api-schemas.md#infigocontextinfo) |  | yes | Context information containing any errors, warnings, or messages from the operation. |
| `HelpUrl` | `string` |  | yes | URL to documentation or help resources for troubleshooting issues with this endpoint. |
| `Message` | `string` |  | yes | A human-readable message describing the result of the operation. |

### InfigoItem

Represents a single variable item within the request

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `VariableSetName` | `string` | yes | yes | Variable set name. |
| `VariableItemName` | `string` | yes | yes | Variable item name. |
| `Value` | `string` |  | yes | Value (optional). |

### InfigoItemStatus

Workflow status codes tracking the lifecycle of an order line item from creation through fulfillment. Possible values: - `0` - Nothing - Initial state before item creation. - `1` - Creating - Item is being created in the system. - `2` - InBasket - Item is in the shopping basket, not yet ordered. - `3` - Ordered - Item has been ordered and payment confirmed. - `4` - OutputCreationStarted - Print-ready output file generation has begun. - `5` - OutputCreated - Print-ready output files have been successfully generated. - `6` - OutputCreationFailed - Output file generation failed; requires investigation. - `7` - InHotFolder - Output files have been placed in a hot folder for printing. - `8` - Printed - Item has been printed. - `9` - Shipped - Item has been shipped to the customer. - `10` - AwaitingApproval - Item requires approval before proceeding. - `11` - AwaitingData - Item is waiting for variable data to be provided. - `12` - AwaitingParts - Item is waiting for component parts to be available. - `13` - AwaitingProof - Item is waiting for proof approval from customer. - `14` - InArtworking - Item is being processed by the artwork team. - `15` - InFinishing - Item is in the finishing stage (binding, cutting, etc.). - `16` - InPacking - Item is being packed for shipment. - `17` - InProduction - Item is in production/printing. - `18` - InReprographics - Item is in reprographics processing. - `19` - OnHold - Item is on hold; processing paused. - `20` - FutureOrder - Future-dated order; processing blocked until release date. - `21` - UnapprovedOrder - Order requires approval; acts as a processing blocker. - `22` - Rejected - Item was rejected during approval workflow. - `23` - Approved - Item has been approved and can proceed. - `24` - RecreationRequested - Output recreation has been requested. - `25` - OutputDownloaded - Output files have been downloaded by an external system. - `26` - OutputVerified - Downloaded output has been verified by external system. - `27` - SentEmail - Email delivery completed successfully. - `28` - SentEmailFailed - Email delivery failed. - `29` - SmsDispatched - SMS delivery completed successfully. - `30` - EmailBounced - Email bounced back; delivery failed. - `31` - EmailBouncedAndPrintJobCreated - Email bounced and a print job copy was created as fallback. - `32` - PrintJobVersion - This job is a print copy created from another job (e.g., email bounce fallback). - `33` - NoEmailBounceActionRequired - Email bounce detected but no action required. - `34` - SmsDispatching - SMS is being dispatched. - `35` - MisNotified - MIS system has been notified about this item. - `36` - TemplateProductCreated - Template product was successfully created. - `37` - TemplateProductCreationFailed - Template product creation failed. - `38` - ExternalOutputRequested - External output generation has been requested. - `39` - ExternalOutputJobClosed - External output job has been closed. - `40` - ActionRun - Automated action has been executed on this item. - `41` - MisNotificationRetrigger - MIS notification is being retriggered. - `46` - ReadyForCollection - Item is ready for customer collection. - `49` - Blocked - Item is blocked from processing. - `50` - ArtworkUploaded - Customer artwork has been uploaded. - `51` - MisOrderProcessed - MIS has processed this order. - `52` - MisAssetsOk - MIS has confirmed assets are valid. - `53` - MisAssetsFailed - MIS asset validation failed. - `54` - MisFailed - MIS processing failed. - `55` - CustomStatus - Custom status applied via workflow or integration. - `56` - CustomStatusHidden - Hidden custom status for internal tracking. - `57` - MisAdditionalActionRequired - MIS requires additional action to proceed. - `58` - MisManifested - Item has been manifested in MIS for shipping. - `59` - CopyToHotFolderFailed - Failed to copy output to hot folder. - `60` - CopyToHotFolderSkipped - Hot folder copy was skipped (e.g., duplicate prevention). - `61` - PartiallyApproved - Item has received partial approval. - `62` - JobDataDeleted - Job data has been deleted (cleanup/GDPR). - `63` - ValidationFailed - Item failed validation checks. - `64` - ValidationFinished - Item passed validation checks. - `65` - ApprovalJobUpdated - Approval job has been updated. - `66` - MisPartiallyFailed - MIS processing partially failed. - `67` - OutputDeleted - Output files have been deleted. - `68` - MisShipped - MIS has confirmed shipment. - `69` - MisSkipped - MIS processing was skipped. - `70` - RequiresFinalize - Item requires finalization before completion. - `71` - ShippedQuantity - Partial quantity has been shipped. - `72` - MisCustomStatus - Custom status assigned by MIS integration. - `73` - Cancelled - Item has been cancelled. - `74` - JobTicketDownloaded - Job ticket has been downloaded. - `75` - JobTicketVerified - Job ticket has been verified. - `76` - StatusManuallyRemoved - Status was manually removed by an administrator.

Type: `integer` enum: `0`, `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`, `13`, `14`, `15`, `16`, `17`, `18`, `19`, `20`, `21`, `22`, `23`, `24`, `25`, `26`, `27`, `28`, `29`, `30`, `31`, `32`, `33`, `34`, `35`, `36`, `37`, `38`, `39`, `40`, `41`, `46`, `49`, `50`, `51`, `52`, `53`, `54`, `55`, `56`, `57`, `58`, `59`, `60`, `61`, `62`, `63`, `64`, `65`, `66`, `67`, `68`, `69`, `70`, `71`, `72`, `73`, `74`, `75`, `76`

### InfigoItemStatusUpdate

Status values that can be applied to order line items via the UpdateItemStatus API. Possible values: - `8` - Printed - Item has been printed. - `9` - Shipped - Item has been shipped to customer. - `11` - AwaitingData - Waiting for additional data or information. - `12` - AwaitingParts - Waiting for required parts or materials. - `13` - AwaitingProof - Awaiting customer proof approval. - `14` - InArtworking - Item in artworking for design modifications. - `15` - InFinishing - Item in finishing (binding, laminating, etc.). - `16` - InPacking - Item being packed for shipping. - `17` - InProduction - Item in production/manufacturing. - `18` - InReprographics - Item in reprographics processing. - `19` - OnHold - Item on hold pending issue resolution. - `26` - OutputVerified - Output verified and ready for production. - `46` - ReadyForCollection - Ready for customer collection (pickup orders). - `49` - Blocked - Blocked due to error requiring attention. - `51` - MisOrderProcessed - MIS has processed the order. - `52` - MisAssetsOk - MIS confirmed assets are valid. - `53` - MisAssetsFailed - MIS reported asset failure. - `73` - Cancelled - Item cancelled; will not be fulfilled.

Type: `integer` enum: `8`, `9`, `11`, `12`, `13`, `14`, `15`, `16`, `17`, `18`, `19`, `26`, `46`, `49`, `51`, `52`, `53`, `73`

### InfigoItemType

Identifies the kind of product item and the production/personalisation workflow it follows. Possible values: - `10` - Normal - A standard product with no special production workflow. - `20` - Variable - A variable-data product configured through selectable attribute options. - `30` - Static - A static product with no personalisation or online editing. - `40` - MultiPart - A multi-part product composed of several constituent parts. - `50` - Dynamic - A dynamic product personalised through the online editor. - `60` - Sms - An SMS product type. - `70` - Symphony - A Symphony dynamic-editor product. - `80` - Custom - A custom product type with bespoke handling.

Type: `integer` enum: `10`, `20`, `30`, `40`, `50`, `60`, `70`, `80`

### InfigoJob

Represents a file processing job in the hot folder system. Jobs track files uploaded for processing through hot folders with their status and verification information.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `HotFolderId` | `integer` |  |  | The ID of the hot folder this job belongs to. |
| `FileName` | `string` |  | yes | The original file name of the uploaded file. |
| `DownloadId` | `string` |  | yes | The unique download identifier (GUID) for retrieving the processed file. |
| `Status` | [`InfigoJobStatusEnum`](infigo-api-schemas.md#infigojobstatusenum) |  |  | The current processing status of the job. Values vary by job type and processing stage. Possible values: - `0` - Created - Job has been created but download has not started - `1` - Downloading - Job is currently downloading the file - `2` - Downloaded - Job has successfully completed the download - `3` - Failed - Job failed to complete the download |
| `FileSize` | `integer(int64)` |  |  | The size of the uploaded file in bytes. |
| `IntegrityVerification` | `string` |  | yes | A hash or checksum value for verifying file integrity after upload/download. |

### InfigoJobDuplicatedResponse

Response model returned after successfully duplicating an editor job. Contains the unique identifier of the newly created duplicate job.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `JobId` | `string` |  | yes | The unique identifier (Job ID) of the newly created duplicate job. Use this ID to access the duplicated job in subsequent API calls or editor operations. |

### InfigoJobStatusEnum

Status of a download job indicating its current state Possible values: - `0` - Created - Job has been created but download has not started - `1` - Downloading - Job is currently downloading the file - `2` - Downloaded - Job has successfully completed the download - `3` - Failed - Job failed to complete the download

Type: `integer` enum: `0`, `1`, `2`, `3`

### InfigoJsonPatchOperation

One JSON Patch (RFC 6902) operation.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `op` | `string` |  | yes | The operation: add, remove, replace, move, copy or test. |
| `path` | `string` |  | yes | JSON Pointer (RFC 6901) to the target, using the field names of the GET response, e.g. /SpecificationAttributes/2/AttributeOption. Use '-' as the last segment to append to an array. |
| `from` | `string` |  | yes | JSON Pointer to the source value, for move and copy. |
| `value` | `object` |  | yes | The value for add, replace and test. |

### InfigoKeyValuePair_2_String_String

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Key` | `string` |  | yes |  |
| `Value` | `string` |  | yes |  |

### InfigoLowStockActivity

Represents the action taken when a product variant reaches its low-stock threshold. Possible values: - `0` - Nothing - Take no action when stock runs low. - `1` - EnableOrDisableBuyButton - Enable or disable the buy button based on stock availability. - `2` - PublishOrUnpublish - Publish or unpublish the product based on stock availability. - `3` - OnlyDisableBuyButton - Disable the buy button when stock runs low. - `4` - OnlyUnpublish - Unpublish the product when stock runs low.

Type: `integer` enum: `0`, `1`, `2`, `3`, `4`

### InfigoManageInventoryMethod

Represents the method used to manage and track product variant inventory. Possible values: - `0` - DontManageStock - `1` - ManageStock - `2` - ManageStockByAttributes

Type: `integer` enum: `0`, `1`, `2`

### InfigoMisCapabilityModel

Context model for checking MIS plugin capabilities. Pass this structure in the Context field when Category is MisPlugin.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `PluginName` | `string` | yes | yes | The system name of the MIS plugin to check (e.g., 'MIS.PrintIQ', 'MIS.Symphony'). Must match an installed and configured MIS plugin. |
| `SettingName` | `string` | yes | yes | The specific setting name to retrieve from the MIS plugin configuration. Available settings vary by plugin type. |

### InfigoMisEntityTypeModel

Entity types that can be linked to external MIS systems via external references. Possible values: - `0` - ProductVariant - Product variant (SKU-level product entity). - `1` - Order - Order record. - `2` - Address - Customer or company address. - `3` - Customer - Customer account. - `4` - Department - Department within a B2B organization. - `5` - SymphonyItemPrint - Symphony print item. - `6` - SymphonyItemGroup - Symphony item group. - `7` - ProductVariantAttribute - Product variant attribute definition. - `8` - ProductVariantAttributeValue - Product variant attribute value. - `9` - ProductGroupAttribute - Product group attribute definition. - `10` - ProductGroupAttributeValue - Product group attribute value. - `11` - CheckoutAttribute - Checkout attribute. - `12` - ProductSpecificationAttribute - Product specification attribute. - `13` - DeliveryMethod - Delivery/shipping method. - `14` - MisApi - MIS API configuration. - `15` - ProductVariantAttributeCombination - Product variant attribute combination (variant). - `16` - ProductGroupAttributeCombination - Product group attribute combination. - `17` - ProductGroup - Product group. - `18` - OrderLine - Order line item (job). - `19` - CheckoutAttributeValue - Checkout attribute value. - `20` - Language - Language configuration. - `21` - Country - Country configuration. - `22` - SavedQuote - Saved quote. - `23` - HotFolder - Hot folder configuration. - `24` - UploadLocation - Upload location configuration. - `25` - Category - Product category. - `26` - MessageTemplate - Email/message template. - `27` - Supplier - Supplier record. - `28` - EditableContent - Editable content block. - `29` - TaxCategory - Tax category. - `30` - CustomerRole - Customer role/group. - `31` - Storefront - `32` - RequestContextGroup - Request context group. - `33` - ShoppingCartItem - Shopping cart item. - `34` - ApiAuthToken - API authentication token. - `35` - JobId - Job identifier. - `36` - Discount - Discount / promo code.

Type: `integer` enum: `0`, `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`, `13`, `14`, `15`, `16`, `17`, `18`, `19`, `20`, `21`, `22`, `23`, `24`, `25`, `26`, `27`, `28`, `29`, `30`, `31`, `32`, `33`, `34`, `35`, `36`

### InfigoMultipartEditorMode

Possible values: - `0` - Normal - `1` - Iframe - `2` - EmbeddedIframe

Type: `integer` enum: `0`, `1`, `2`

### InfigoOrderByFilter

Specifies the field to order dynamic products by Possible values: - `0` - Id - Order by product ID - `1` - Name - Order by product name

Type: `integer` enum: `0`, `1`

### InfigoOrderItem

Comprehensive order model containing complete order details including customer information, line items, addresses, payment details, shipping information, and financial totals. This is the primary response model for order retrieval APIs.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Id` | `integer` |  |  | The unique identifier of the order in the system database. |
| `OrderGuid` | `string(uuid)` |  |  | A globally unique identifier (GUID) for the order, used for cross-system references and external integrations. |
| `CustomerId` | `integer` |  |  | The unique identifier of the customer who placed this order. |
| `CustomerEmail` | `string` |  | yes | The email address of the customer at the time the order was placed. |
| `CustomerUserName` | `string` |  | yes | The username of the customer who placed the order. |
| `UserIdentifier` | `string(uuid)` |  |  | The external user identifier (GUID) for the customer, used in SSO and external system integrations. |
| `CustomerLanguageId` | `integer` |  |  | The language ID preference of the customer at order time, determines localization of communications. |
| `CustomerIp` | `string` |  | yes | The IP address from which the order was placed, useful for fraud detection and geographic analysis. |
| `OrderLineItems` | `string`[] |  | yes | Array of order line item identifiers (job IDs) included in this order. Use OrderlineItem API endpoints to retrieve detailed information about each line item. |
| `DepartmentId` | `integer` |  | yes | The department ID if the customer belongs to a department structure (B2B scenarios). Null for non-departmental orders. |
| `Status` | [`InfigoOrderStatus`](infigo-api-schemas.md#infigoorderstatus) |  |  | The overall order status representing the order lifecycle stage. Values: 10=Open, 20=Paid, 30=Shipped, 40=Complete, 50=Cancelled, 60=Delivered. Possible values: - `10` - Open - Order created but payment not yet received. - `20` - Paid - Payment received and confirmed. - `30` - Shipped - Order has been shipped to the customer. - `40` - Complete - Order fully processed and closed. - `50` - Cancelled - Order was cancelled before completion. - `60` - Delivered - Order delivered to the customer. |
| `BillingAddress` | [`InfigoApiAddress`](infigo-api-schemas.md#infigoapiaddress) |  | yes | The billing address associated with this order, used for invoicing and payment verification. |
| `ShippingAddress` | [`InfigoApiAddress`](infigo-api-schemas.md#infigoapiaddress) |  | yes | The shipping/delivery address for this order. May differ from billing address. |
| `ShippingType` | `string` |  | yes | The human-readable shipping method name selected by the customer (e.g., 'Standard Delivery', 'Express'). |
| `CustomerCurrencyCode` | `string` |  | yes | The three-letter ISO currency code used for this order (e.g., 'GBP', 'USD', 'EUR'). |
| `ShippingCost` | `number(decimal)` |  |  | The shipping cost charged for this order in the order's currency. |
| `Tax` | `number(decimal)` |  |  | The total tax amount for the order in the order's currency. |
| `OrderTotal` | `number(decimal)` |  |  | The grand total of the order including all line items, shipping, and tax. This is the final amount charged. |
| `PurchaseOrderNumber` | `string` |  | yes | The purchase order number provided by the customer for their internal reference (B2B scenarios). |
| `CostCode` | `string` |  | yes | The cost code the order is billed against, selected by the customer during checkout, supplied when the order was recorded through the API, or updated afterwards. Empty when the order has no cost code. |
| `OrderDate` | `string(date-time)` |  | yes | The date and time when the order was placed (UTC). |
| `BudgetUsed` | `number(decimal)` |  |  | The amount of customer budget used for this order (for budget-controlled accounts). |
| `CustomTags` | [`InfigoApiCustomTags`](infigo-api-schemas.md#infigoapicustomtags) |  | yes | Custom tags associated with this order for categorization and filtering. |
| `CustomData1` | `string` |  | yes | Custom data field for storing additional order-level information. Usage varies by implementation. |
| `TrackingNumber` | `string` |  | yes | The shipment tracking number provided by the carrier for order tracking. |
| `OrderState` | [`InfigoOrderStateValues`](infigo-api-schemas.md#infigoorderstatevalues) |  |  | The order state in the workflow. Values: 10=Pending, 20=Processing, 30=Complete, 40=Cancelled. Possible values: - `10` - Pending - Order awaiting processing. - `20` - Processing - Order actively being processed. - `30` - Complete - Order processing completed. - `40` - Cancelled - Order processing was cancelled. |
| `ShippingState` | [`InfigoShippingStateValues`](infigo-api-schemas.md#infigoshippingstatevalues) |  |  | The shipping fulfillment state. Values: 10=ShippingNotRequired, 20=NotYetShipped, 30=Shipped, 40=Delivered. Possible values: - `10` - ShippingNotRequired - Order contains only digital products; no shipping required. - `20` - NotYetShipped - Order awaiting shipment. - `30` - Shipped - Order has been dispatched to carrier. - `40` - Delivered - Order delivered to recipient. |
| `PaymentState` | [`InfigoPaymentStateValues`](infigo-api-schemas.md#infigopaymentstatevalues) |  |  | The payment processing state. Values: 10=Pending, 20=Authorized, 30=Paid, 35=PartiallyRefunded, 40=Refunded, 50=Voided, 60=Cancelled. Possible values: - `10` - Pending - Payment initiated but not yet processed. - `20` - Authorized - Payment authorized but not yet captured. - `30` - Paid - Payment captured and funds received. - `35` - PartiallyRefunded - A portion of the payment has been refunded. - `40` - Refunded - Full payment amount has been refunded. - `50` - Voided - Payment authorization was voided before capture. - `60` - Cancelled - Payment was cancelled. |
| `MisConfigurations` | [`InfigoApiMisConfig`](infigo-api-schemas.md#infigoapimisconfig)[] |  | yes | MIS configuration mappings for integration with external MIS systems. |
| `CheckoutAttributes` | [`InfigoCheckoutAttribute`](infigo-api-schemas.md#infigocheckoutattribute)[] |  | yes | List of checkout attributes and their values selected during the checkout process (e.g., gift wrapping, special instructions). |
| `Data` | map<string, `string`> |  |  | Custom API metadata stored as key-value pairs. Use this for storing arbitrary order-level data for integrations. |
| `ExtraData` | map<string, `string`> |  |  | The order-level extra data (for example the PunchOut cXML) as key-value pairs. Order line extra data is available from the order line item endpoint. Only populated when includeExtraData=true is requested; filtered by extraDataRegexFilter when supplied. |
| `CurrencyRate` | `number(decimal)` |  |  | The exchange rate between the customer's currency and the store's primary currency at order time. |
| `VatNumber` | `string` |  | yes | The customer's VAT/Tax registration number if provided during checkout (B2B scenarios). |
| `OrderSubtotalInclTax` | `number(decimal)` |  |  | Order subtotal including tax (sum of all line item prices before shipping and order-level discounts). |
| `OrderSubtotalExclTax` | `number(decimal)` |  |  | Order subtotal excluding tax (sum of all line item prices before shipping and order-level discounts). |
| `OrderSubTotalDiscountInclTax` | `number(decimal)` |  |  | Subtotal discount amount including tax (promotional discounts applied at order level). |
| `OrderSubTotalDiscountExclTax` | `number(decimal)` |  |  | Subtotal discount amount excluding tax (promotional discounts applied at order level). |
| `DiscountCodes` | `string`[] |  | yes | List of discount/coupon codes applied to this order. |
| `TaxRates` | `string` |  | yes | Tax rates breakdown as a formatted string (legacy format, use TaxRatesList for structured data). |
| `TaxRatesList` | [`InfigoApiTaxRate`](infigo-api-schemas.md#infigoapitaxrate)[] |  | yes | Structured list of tax rates applied to the order with amounts per rate. |
| `OrderTax` | `number(decimal)` |  |  | Total tax amount calculated for the order. |
| `OrderDiscount` | `number(decimal)` |  |  | Total discount amount applied to the order. |
| `RefundedAmount` | `number(decimal)` |  |  | Amount that has been refunded from this order (partial or full refunds). |
| `OrderWeight` | `number(decimal)` |  |  | Total physical weight of the order for shipping calculations. |
| `RewardPointsWereAdded` | `boolean` |  |  | Indicates whether reward points were earned and added to the customer's account for this order. |
| `AffiliateId` | `integer` |  | yes | The affiliate ID if this order was attributed to an affiliate marketing partner. |
| `PaymentMethodSystemName` | `string` |  | yes | The system name identifier of the payment method used (e.g., 'Payments.Stripe', 'Payments.PayPal'). |
| `PaymentMethodAdditionalFeeInclTax` | `number(decimal)` |  |  | Additional fee charged by the payment method including tax (e.g., payment processing surcharge). |
| `PaymentMethodAdditionalFeeExclTax` | `number(decimal)` |  |  | Additional fee charged by the payment method excluding tax. |
| `AuthorizationTransactionId` | `string` |  | yes | Transaction ID from the payment authorization request. |
| `AuthorizationTransactionCode` | `string` |  | yes | Authorization code returned by the payment gateway. |
| `AuthorizationTransactionResult` | `string` |  | yes | Result message from the payment authorization (success/failure details). |
| `CaptureTransactionId` | `string` |  | yes | Transaction ID from the payment capture/settlement. |
| `CaptureTransactionResult` | `string` |  | yes | Result message from the payment capture/settlement. |
| `SubscriptionTransactionId` | `string` |  | yes | Subscription/recurring payment transaction ID if applicable. |
| `ActualShippingMethod` | `string` |  | yes | The actual shipping method name as displayed to the customer. |
| `ShippingMethodSystemName` | `string` |  | yes | The system name identifier of the shipping method used. |
| `ShippingMethodCode` | `string` |  | yes | The shipping method code for integration with fulfillment systems. |
| `ShippingRateComputationMethodSystemName` | `string` |  | yes | The system name of the shipping rate computation plugin that calculated the shipping cost. |
| `OrderShippingInclTax` | `number(decimal)` |  |  | Shipping cost including tax. |
| `OrderShippingExclTax` | `number(decimal)` |  |  | Shipping cost excluding tax. |
| `ShippingTaxRate` | `number(decimal)` |  |  | The tax rate applied to shipping charges. |
| `ShippedDateUtc` | `string(date-time)` |  | yes | The date and time when the order was shipped (UTC). |
| `DeliveryDateUtc` | `string(date-time)` |  | yes | The date and time when the order was delivered (UTC). |
| `DispatchBy` | `string(date-time)` |  | yes | The target date by which the order should be dispatched. |
| `DeliverBy` | `string(date-time)` |  | yes | The target date by which the order should be delivered. |
| `OrderProcessingFeeExclTax` | `number(decimal)` |  |  | Order processing fee excluding tax (administrative fee for processing the order). |
| `OrderProcessingFeeInclTax` | `number(decimal)` |  |  | Order processing fee including tax. |
| `OrderLineHandlingFeeExclTax` | `number(decimal)` |  |  | Order line handling fee excluding tax (fee per order line for handling). |
| `OrderLineHandlingFeeInclTax` | `number(decimal)` |  |  | Order line handling fee including tax. |
| `ProductHandlingFeeExclTax` | `number(decimal)` |  |  | Product handling fee excluding tax (fee for special product handling requirements). |
| `ProductHandlingFeeInclTax` | `number(decimal)` |  |  | Product handling fee including tax. |
| `ShippingProcessingFee` | `number(decimal)` |  |  | Shipping processing fee: tax-exempt per-country surcharge for the shipping destination, in the primary store currency. |

### InfigoOrderlineItem

Represents an order line item (job) containing product details, pricing, fulfillment status, and customization data. Each order consists of one or more line items, where each item represents a product purchased by the customer.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Id` | `string` |  | yes | Unique identifier (job ID) for this order line item. |
| `OrderId` | `integer` |  | yes | The unique identifier of the order this line item belongs to. |
| `OpvId` | `integer` |  |  | Order product variant ID linking to the shopping cart entry. |
| `OrderLineItemGuid` | `string(uuid)` |  |  | Globally unique identifier for cross-system reference. |
| `ProductId` | `integer` |  |  | Product ID this line item was created from. |
| `CustomerId` | `integer` |  | yes | Customer ID who owns this line item. |
| `Name` | `string` |  | yes | Display name of the product. |
| `CreatedOnUtc` | `string(date-time)` |  |  | UTC timestamp when this line item was created. |
| `Status` | [`InfigoItemStatus`](infigo-api-schemas.md#infigoitemstatus) |  |  | Current workflow status code. Multiple statuses can be applied simultaneously to track progress. Possible values: - `0` - Nothing - Initial state before item creation. - `1` - Creating - Item is being created in the system. - `2` - InBasket - Item is in the shopping basket, not yet ordered. - `3` - Ordered - Item has been ordered and payment confirmed. - `4` - OutputCreationStarted - Print-ready output file generation has begun. - `5` - OutputCreated - Print-ready output files have been successfully generated. - `6` - OutputCreationFailed - Output file generation failed; requires investigation. - `7` - InHotFolder - Output files have been placed in a hot folder for printing. - `8` - Printed - Item has been printed. - `9` - Shipped - Item has been shipped to the customer. - `10` - AwaitingApproval - Item requires approval before proceeding. - `11` - AwaitingData - Item is waiting for variable data to be provided. - `12` - AwaitingParts - Item is waiting for component parts to be available. - `13` - AwaitingProof - Item is waiting for proof approval from customer. - `14` - InArtworking - Item is being processed by the artwork team. - `15` - InFinishing - Item is in the finishing stage (binding, cutting, etc.). - `16` - InPacking - Item is being packed for shipment. - `17` - InProduction - Item is in production/printing. - `18` - InReprographics - Item is in reprographics processing. - `19` - OnHold - Item is on hold; processing paused. - `20` - FutureOrder - Future-dated order; processing blocked until release date. - `21` - UnapprovedOrder - Order requires approval; acts as a processing blocker. - `22` - Rejected - Item was rejected during approval workflow. - `23` - Approved - Item has been approved and can proceed. - `24` - RecreationRequested - Output recreation has been requested. - `25` - OutputDownloaded - Output files have been downloaded by an external system. - `26` - OutputVerified - Downloaded output has been verified by external system. - `27` - SentEmail - Email delivery completed successfully. - `28` - SentEmailFailed - Email delivery failed. - `29` - SmsDispatched - SMS delivery completed successfully. - `30` - EmailBounced - Email bounced back; delivery failed. - `31` - EmailBouncedAndPrintJobCreated - Email bounced and a print job copy was created as fallback. - `32` - PrintJobVersion - This job is a print copy created from another job (e.g., email bounce fallback). - `33` - NoEmailBounceActionRequired - Email bounce detected but no action required. - `34` - SmsDispatching - SMS is being dispatched. - `35` - MisNotified - MIS system has been notified about this item. - `36` - TemplateProductCreated - Template product was successfully created. - `37` - TemplateProductCreationFailed - Template product creation failed. - `38` - ExternalOutputRequested - External output generation has been requested. - `39` - ExternalOutputJobClosed - External output job has been closed. - `40` - ActionRun - Automated action has been executed on this item. - `41` - MisNotificationRetrigger - MIS notification is being retriggered. - `46` - ReadyForCollection - Item is ready for customer collection. - `49` - Blocked - Item is blocked from processing. - `50` - ArtworkUploaded - Customer artwork has been uploaded. - `51` - MisOrderProcessed - MIS has processed this order. - `52` - MisAssetsOk - MIS has confirmed assets are valid. - `53` - MisAssetsFailed - MIS asset validation failed. - `54` - MisFailed - MIS processing failed. - `55` - CustomStatus - Custom status applied via workflow or integration. - `56` - CustomStatusHidden - Hidden custom status for internal tracking. - `57` - MisAdditionalActionRequired - MIS requires additional action to proceed. - `58` - MisManifested - Item has been manifested in MIS for shipping. - `59` - CopyToHotFolderFailed - Failed to copy output to hot folder. - `60` - CopyToHotFolderSkipped - Hot folder copy was skipped (e.g., duplicate prevention). - `61` - PartiallyApproved - Item has received partial approval. - `62` - JobDataDeleted - Job data has been deleted (cleanup/GDPR). - `63` - ValidationFailed - Item failed validation checks. - `64` - ValidationFinished - Item passed validation checks. - `65` - ApprovalJobUpdated - Approval job has been updated. - `66` - MisPartiallyFailed - MIS processing partially failed. - `67` - OutputDeleted - Output files have been deleted. - `68` - MisShipped - MIS has confirmed shipment. - `69` - MisSkipped - MIS processing was skipped. - `70` - RequiresFinalize - Item requires finalization before completion. - `71` - ShippedQuantity - Partial quantity has been shipped. - `72` - MisCustomStatus - Custom status assigned by MIS integration. - `73` - Cancelled - Item has been cancelled. - `74` - JobTicketDownloaded - Job ticket has been downloaded. - `75` - JobTicketVerified - Job ticket has been verified. - `76` - StatusManuallyRemoved - Status was manually removed by an administrator. |
| `IsCancelled` | `boolean` |  |  | Indicates if the item has been cancelled. |
| `Type` | [`InfigoOrderlineItemItemType`](infigo-api-schemas.md#infigoorderlineitemitemtype) |  |  | Product type classification. Possible values: - `10` - Normal - Standard e-commerce product without editor customization. - `20` - Variable - Variable data product allowing customer personalization via the editor. - `30` - Static - Static PDF product with fixed, non-editable design. - `40` - MultiPart - Multi-part product containing multiple components or documents. - `50` - Dynamic - Dynamic product with programmatically generated content. - `70` - Symphony - Symphony integration product for external workflow processing. |
| `DownloadCount` | `integer` |  |  | Number of times output files have been downloaded. |
| `PreviewUrls` | `string`[] |  | yes | URLs to preview images of the personalized product. |
| `ThumbnailUrls` | `string`[] |  | yes | URLs to thumbnail images for display in lists. |
| `Tags` | `string`[] |  | yes | Tags assigned to this item for categorization and filtering. |
| `Price` | `number(decimal)` |  |  | Total price for this line item. |
| `Quantity` | `integer` |  |  | Ordered quantity. |
| `ShippedQuantity` | `integer` |  |  | Quantity that has been shipped. |
| `Notes` | `string` |  | yes | Customer or admin notes attached to this item. |
| `CustomName` | `string` |  | yes | Customer-defined name for personalized items. |
| `Sku` | `string` |  | yes | Stock Keeping Unit code for inventory tracking. |
| `UnitPriceInclTax` | `number(decimal)` |  |  | Unit price including tax. |
| `UnitPriceExclTax` | `number(decimal)` |  |  | Unit price excluding tax. |
| `SubTotalPriceInclTax` | `number(decimal)` |  |  | Subtotal (quantity × unit price) including tax. |
| `SubTotalPriceExclTax` | `number(decimal)` |  |  | Subtotal (quantity × unit price) excluding tax. |
| `DiscountAmountInclTax` | `number(decimal)` |  |  | Discount amount applied, including tax. |
| `DiscountAmountExclTax` | `number(decimal)` |  |  | Discount amount applied, excluding tax. |
| `Quote` | [`InfigoApiQuoteEntity`](infigo-api-schemas.md#infigoapiquoteentity) |  | yes | Quote information if this item was created from a quote. |
| `CustomTags` | [`InfigoApiCustomTags`](infigo-api-schemas.md#infigoapicustomtags) |  | yes | Custom tags for categorization and integration purposes. |
| `CustomData1` | `string` |  | yes | Custom data field for integration-specific information. |
| `History` | [`InfigoOrderLineItemHistoryItem`](infigo-api-schemas.md#infigoorderlineitemhistoryitem)[] |  | yes | Status change history for audit trail. |
| `Group` | [`InfigoOrderLineItemGroup`](infigo-api-schemas.md#infigoorderlineitemgroup) |  | yes | Product group this item belongs to. |
| `MisConfigurations` | [`InfigoApiMisConfig`](infigo-api-schemas.md#infigoapimisconfig)[] |  | yes | MIS integration configuration mappings. |
| `ProductAttributes` | [`InfigoProductAttribute`](infigo-api-schemas.md#infigoproductattribute)[] |  | yes | Product attributes and selected values for this item. |
| `DeliveryType` | `string`[] |  | yes | Delivery types applicable to this item (e.g., 'print', 'digital'). |
| `LineNumber` | `integer` |  |  | Position of this item within the order. |
| `Variables` | [`InfigoApiVariableSet_1_ApiVariableItem`](infigo-api-schemas.md#infigoapivariableset_1_apivariableitem)[] |  | yes | Variable data sets containing personalization field values. |
| `AssetDetails` | [`InfigoAssetDetail`](infigo-api-schemas.md#infigoassetdetail)[] |  | yes | Asset details for multipart products containing download URLs for each asset part. |
| `GenericJobFiles` | [`InfigoGenericJobFile`](infigo-api-schemas.md#infigogenericjobfile)[] |  | yes | Generic job files from the multipart product working folder. |
| `ExtraData` | map<string, `string`> |  |  | The extra data held against this order line as key-value pairs. Only populated when includeExtraData=true is requested; filtered by extraDataRegexFilter when supplied. |

### InfigoOrderLineItemGroup

Product group this item belongs to.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Id` | `integer` |  |  | Unique identifier of the product group. |
| `Name` | `string` |  | yes | Display name of the product group. |
| `Description` | `string` |  | yes | Description of the product group. |

### InfigoOrderLineItemHistoryItem

A history entry recording a status change for an order line item. Provides audit trail of status transitions throughout the order lifecycle.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Status` | [`InfigoItemStatus`](infigo-api-schemas.md#infigoitemstatus) |  |  | The status that was set at this point in history. Possible values: - `0` - Nothing - Initial state before item creation. - `1` - Creating - Item is being created in the system. - `2` - InBasket - Item is in the shopping basket, not yet ordered. - `3` - Ordered - Item has been ordered and payment confirmed. - `4` - OutputCreationStarted - Print-ready output file generation has begun. - `5` - OutputCreated - Print-ready output files have been successfully generated. - `6` - OutputCreationFailed - Output file generation failed; requires investigation. - `7` - InHotFolder - Output files have been placed in a hot folder for printing. - `8` - Printed - Item has been printed. - `9` - Shipped - Item has been shipped to the customer. - `10` - AwaitingApproval - Item requires approval before proceeding. - `11` - AwaitingData - Item is waiting for variable data to be provided. - `12` - AwaitingParts - Item is waiting for component parts to be available. - `13` - AwaitingProof - Item is waiting for proof approval from customer. - `14` - InArtworking - Item is being processed by the artwork team. - `15` - InFinishing - Item is in the finishing stage (binding, cutting, etc.). - `16` - InPacking - Item is being packed for shipment. - `17` - InProduction - Item is in production/printing. - `18` - InReprographics - Item is in reprographics processing. - `19` - OnHold - Item is on hold; processing paused. - `20` - FutureOrder - Future-dated order; processing blocked until release date. - `21` - UnapprovedOrder - Order requires approval; acts as a processing blocker. - `22` - Rejected - Item was rejected during approval workflow. - `23` - Approved - Item has been approved and can proceed. - `24` - RecreationRequested - Output recreation has been requested. - `25` - OutputDownloaded - Output files have been downloaded by an external system. - `26` - OutputVerified - Downloaded output has been verified by external system. - `27` - SentEmail - Email delivery completed successfully. - `28` - SentEmailFailed - Email delivery failed. - `29` - SmsDispatched - SMS delivery completed successfully. - `30` - EmailBounced - Email bounced back; delivery failed. - `31` - EmailBouncedAndPrintJobCreated - Email bounced and a print job copy was created as fallback. - `32` - PrintJobVersion - This job is a print copy created from another job (e.g., email bounce fallback). - `33` - NoEmailBounceActionRequired - Email bounce detected but no action required. - `34` - SmsDispatching - SMS is being dispatched. - `35` - MisNotified - MIS system has been notified about this item. - `36` - TemplateProductCreated - Template product was successfully created. - `37` - TemplateProductCreationFailed - Template product creation failed. - `38` - ExternalOutputRequested - External output generation has been requested. - `39` - ExternalOutputJobClosed - External output job has been closed. - `40` - ActionRun - Automated action has been executed on this item. - `41` - MisNotificationRetrigger - MIS notification is being retriggered. - `46` - ReadyForCollection - Item is ready for customer collection. - `49` - Blocked - Item is blocked from processing. - `50` - ArtworkUploaded - Customer artwork has been uploaded. - `51` - MisOrderProcessed - MIS has processed this order. - `52` - MisAssetsOk - MIS has confirmed assets are valid. - `53` - MisAssetsFailed - MIS asset validation failed. - `54` - MisFailed - MIS processing failed. - `55` - CustomStatus - Custom status applied via workflow or integration. - `56` - CustomStatusHidden - Hidden custom status for internal tracking. - `57` - MisAdditionalActionRequired - MIS requires additional action to proceed. - `58` - MisManifested - Item has been manifested in MIS for shipping. - `59` - CopyToHotFolderFailed - Failed to copy output to hot folder. - `60` - CopyToHotFolderSkipped - Hot folder copy was skipped (e.g., duplicate prevention). - `61` - PartiallyApproved - Item has received partial approval. - `62` - JobDataDeleted - Job data has been deleted (cleanup/GDPR). - `63` - ValidationFailed - Item failed validation checks. - `64` - ValidationFinished - Item passed validation checks. - `65` - ApprovalJobUpdated - Approval job has been updated. - `66` - MisPartiallyFailed - MIS processing partially failed. - `67` - OutputDeleted - Output files have been deleted. - `68` - MisShipped - MIS has confirmed shipment. - `69` - MisSkipped - MIS processing was skipped. - `70` - RequiresFinalize - Item requires finalization before completion. - `71` - ShippedQuantity - Partial quantity has been shipped. - `72` - MisCustomStatus - Custom status assigned by MIS integration. - `73` - Cancelled - Item has been cancelled. - `74` - JobTicketDownloaded - Job ticket has been downloaded. - `75` - JobTicketVerified - Job ticket has been verified. - `76` - StatusManuallyRemoved - Status was manually removed by an administrator. |
| `Timestamp` | `string(date-time)` |  |  | The UTC timestamp when this status change occurred. |
| `Info` | `string` |  | yes | Additional information or notes about this status change. |

### InfigoOrderlineItemItemType

Product type classification determining how the item is processed and rendered. Possible values: - `10` - Normal - Standard e-commerce product without editor customization. - `20` - Variable - Variable data product allowing customer personalization via the editor. - `30` - Static - Static PDF product with fixed, non-editable design. - `40` - MultiPart - Multi-part product containing multiple components or documents. - `50` - Dynamic - Dynamic product with programmatically generated content. - `70` - Symphony - Symphony integration product for external workflow processing.

Type: `integer` enum: `10`, `20`, `30`, `40`, `50`, `70`

### InfigoOrderProduct

Request model for updating the status of an Infigo order product. Used to track job processing stages including output generation and job ticket handling.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Id` | `integer` | yes |  | The unique identifier of the Infigo order product to update. |
| `Status` | [`InfigoStatusTypeEnum`](infigo-api-schemas.md#infigostatustypeenum) | yes |  | The new status to set for the order product. Represents processing milestones such as output download, verification, and job ticket handling. Possible values: - `25` - OutputDownloaded - Output file has been downloaded by an external system. - `26` - OutputVerified - Output file has been verified as correct by an external system. - `68` - JobTicketDownloaded - Job ticket has been downloaded by an external system. - `69` - JobTicketVerified - Job ticket has been verified as correct by an external system. |
| `JobType` | `string` | yes | yes | The type of job being updated. Values: 'v'=Variable (Infigo), 's'=Static PDF, 'm'=MultiPart, 'd'=Dynamic, 'g'=Symphony Group. Determines which service handles the status update. |

### InfigoOrderStateValues

Order processing workflow state. Possible values: - `10` - Pending - Order awaiting processing. - `20` - Processing - Order actively being processed. - `30` - Complete - Order processing completed. - `40` - Cancelled - Order processing was cancelled.

Type: `integer` enum: `10`, `20`, `30`, `40`

### InfigoOrderStatus

Order lifecycle status. Progresses forward only (Open→Paid→Shipped→Complete) or to Cancelled. Possible values: - `10` - Open - Order created but payment not yet received. - `20` - Paid - Payment received and confirmed. - `30` - Shipped - Order has been shipped to the customer. - `40` - Complete - Order fully processed and closed. - `50` - Cancelled - Order was cancelled before completion. - `60` - Delivered - Order delivered to the customer.

Type: `integer` enum: `10`, `20`, `30`, `40`, `50`, `60`

### InfigoOutputCreationRequest

Request model for creating print-ready output files from an order line item. Specifies how the generated output should be delivered - either via callback URL, hot folder, or direct download.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `CallbackUrl` | `string` |  | yes | The webhook endpoint URL to be notified when output creation is complete. Required when HotFolderId is not provided. The system will POST output details to this URL. Example: 'https://your-server.com/api/output-ready' |
| `HotFolderId` | `integer` |  | yes | The ID of the hot folder where the generated output file should be placed. Required when CallbackUrl is not provided. Use the HotFolder API to get available hot folder IDs. |
| `DirectDownload` | `boolean` |  | yes | When true, the output will be available for direct download via the Download API. When false, the system will deliver the output to either the CallbackUrl or HotFolder. Default is false. |

### InfigoPageSize

Page dimensions of an asset.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Width` | `number(double)` |  |  | The width of the page. |
| `Height` | `number(double)` |  |  | The height of the page. |

### InfigoPaymentStateValues

Payment processing status for the order. Possible values: - `10` - Pending - Payment initiated but not yet processed. - `20` - Authorized - Payment authorized but not yet captured. - `30` - Paid - Payment captured and funds received. - `35` - PartiallyRefunded - A portion of the payment has been refunded. - `40` - Refunded - Full payment amount has been refunded. - `50` - Voided - Payment authorization was voided before capture. - `60` - Cancelled - Payment was cancelled.

Type: `integer` enum: `10`, `20`, `30`, `35`, `40`, `50`, `60`

### InfigoPlaceOrderHelper

Request model containing optional configuration for the PlaceOrder API operation. Allows overriding default addresses, shipping method, and payment status when placing an order.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `shippingAddress` | [`InfigoApiAddress`](infigo-api-schemas.md#infigoapiaddress) |  | yes | The shipping/delivery address for this order. When provided, overrides the customer's default shipping address. If not specified, the customer's default shipping address will be used. Must include all required address fields for the storefront's configured shipping countries. |
| `billingAddress` | [`InfigoApiAddress`](infigo-api-schemas.md#infigoapiaddress) |  | yes | The billing address for this order. When provided, overrides the customer's default billing address. If not specified, the customer's default billing address will be used. Required for payment processing and invoice generation. |
| `shippingMethod` | `string` |  | yes | The shipping method system name to use for this order (e.g., 'Shipping.FixedRate', 'FreeShipping'). If not specified, the store's default shipping method will be applied. Must be a valid, enabled shipping method for the storefront. |
| `paid` | `boolean` |  | yes | When true, the order will be marked as paid immediately upon creation. Use this for orders paid externally or for B2B invoicing scenarios. Default is false, meaning the order will have a Pending payment status. |

### InfigoPricingScriptInfo

The pricing script attached to this product, if any.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Id` | `integer` |  |  | The unique identifier of the pricing script. |
| `Name` | `string` |  | yes | The name of the pricing script. |
| `Config` | `object` |  |  | The configuration for this product's usage of the pricing script. |

### InfigoPricingScriptRequest

Optional pricing script to attach to the product during creation.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Id` | `integer` |  | yes | The ID of the pricing script to attach. Either this or 'name' must be provided. |
| `Name` | `string` |  | yes | The name of the pricing script to attach. Either this or 'id' must be provided. |
| `Config` | `object` |  |  | Optional JSON configuration for the pricing script. This will be stored as the configuration for this specific product's usage of the pricing script. |

### InfigoPrintLocation

Represents a print location/print facility where jobs can be routed for production. Print locations allow orders to be directed to specific printing facilities based on geographic location, equipment capabilities, or business rules.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Id` | `integer` |  |  | The unique identifier of the print location. |
| `Name` | `string` |  | yes | The display name of the print location (e.g., 'Main Facility', 'East Coast Print Center'). |
| `Description` | `string` |  | yes | A detailed description of the print location including its capabilities, address, or other relevant information. |
| `AccountId` | `integer` |  |  | The storefront/account ID this print location belongs to. |

### InfigoPrintOrderHistoryStatusTypeEnum

Possible values: - `0` - Nothing - `1` - Creating - `2` - InBasket - `3` - Ordered - `4` - OutputCreationStarted - `5` - OutputCreated - `6` - OutputCreationFailed - `7` - InHotFolder - `8` - Printed - `9` - Shipped - `10` - AwaitingApproval - `11` - AwaitingData - `12` - AwaitingParts - `13` - AwaitingProof - `14` - InArtworking - `15` - InFinishing - `16` - InPacking - `17` - InProduction - `18` - InReprographics - `19` - OnHold - `20` - FutureOrder - `21` - UnapprovedOrder - `22` - Rejected - `23` - Approved - `24` - RecreationRequested - `25` - OutputDownloaded - `26` - OutputVerified - `27` - SentEmail - `28` - SentEmailFailed - `29` - SmsDispatched - `30` - EmailBounced - `31` - EmailBouncedAndPrintJobCreated - `32` - PrintJobVersion - `33` - NoEmailBounceActionRequired - `34` - SmsDispatching - `35` - MisNotified - `36` - MisFailed - `37` - TemplateProductCreated - `38` - TemplateProductCreationFailed - `39` - ExternalOutputRequested - `40` - ExternalOutputJobClosed - `41` - ActionRun - `42` - MisNotificationRetrigger - `43` - CustomStatus - `44` - CustomStatusHidden - `45` - MisAdditionalActionRequired - `46` - ReadyForCollection - `47` - MisManifested - `48` - CopyToHotFolderFailed - `49` - Blocked - `50` - ArtworkUploaded - `51` - CopyToHotFolderSkipped - `52` - MisOrderProcessed - `53` - MisAssetsOk - `54` - MisAssetsFailed - `55` - PartiallyApproved - `56` - JobDataDeleted - `57` - ValidationFailed - `58` - ValidationFinished - `59` - MisPartiallyFailed - `60` - ApprovalJobUpdated - `61` - OutputDelete - `62` - MisShipped - `63` - MisSkipped - `64` - AwaitingFinalize - `65` - ShippedQuantity - `66` - MisCustomStatus - `67` - Cancelled - `68` - JobTicketDownloaded - `69` - JobTicketVerified - `70` - StatusManuallyRemoved

Type: `integer` enum: `0`, `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`, `13`, `14`, `15`, `16`, `17`, `18`, `19`, `20`, `21`, `22`, `23`, `24`, `25`, `26`, `27`, `28`, `29`, `30`, `31`, `32`, `33`, `34`, `35`, `36`, `37`, `38`, `39`, `40`, `41`, `42`, `43`, `44`, `45`, `46`, `47`, `48`, `49`, `50`, `51`, `52`, `53`, `54`, `55`, `56`, `57`, `58`, `59`, `60`, `61`, `62`, `63`, `64`, `65`, `66`, `67`, `68`, `69`, `70`

### InfigoProblemDetails

RFC 7807 problem detail response.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Title` | `string` |  | yes | A short, human-readable summary of the problem type. |
| `Status` | `integer` |  |  | The HTTP status code for this problem. |
| `Detail` | `string` |  | yes | A human-readable explanation specific to this occurrence of the problem. |
| `Instance` | `string` |  | yes | A URI reference that identifies the specific occurrence of the problem. |
| `Errors` | [`InfigoApiErrorDetail`](infigo-api-schemas.md#infigoapierrordetail)[] |  | yes | List of field-level error details. |

### InfigoProblemDetailsV2

RFC 7807 problem detail response.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Title` | `string` |  | yes | A short, human-readable summary of the problem type. |
| `Status` | `integer` |  |  | The HTTP status code for this problem. |
| `Detail` | `string` |  | yes | A human-readable explanation specific to this occurrence of the problem. |
| `Instance` | `string` |  | yes | A URI reference that identifies the specific occurrence of the problem. |
| `AttemptedValue` | `object` |  | yes | The value that was attempted and caused the error, if applicable. |
| `Errors` | [`InfigoApiErrorDetailV2`](infigo-api-schemas.md#infigoapierrordetailv2)[] |  | yes | List of field-level error details. |

### InfigoProductAttribute

Product attribute selected for this order line item.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Id` | `integer` |  |  | Unique identifier of the product attribute. |
| `Name` | `string` |  | yes | Display name of the product attribute. |
| `MisConfigurations` | [`InfigoApiMisConfig`](infigo-api-schemas.md#infigoapimisconfig)[] |  | yes | MIS integration mappings for this attribute. |
| `Values` | [`InfigoProductAttributeValue`](infigo-api-schemas.md#infigoproductattributevalue)[] |  | yes | Selected values for this attribute. |

### InfigoProductAttributeCombination

Product attribute combination representing a specific variant of a product. Contains SKU, stock, and settings for a particular set of attribute selections.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Id` | `integer` |  |  | The unique identifier of this attribute combination. |
| `ProductAttributes` | [`InfigoProductAttributeInfo`](infigo-api-schemas.md#infigoproductattributeinfo)[] |  | yes | The list of product attributes with their selected values that define this combination. |
| `AllowOutOfStockOrders` | [`InfigoBackorderMode`](infigo-api-schemas.md#infigobackordermode) |  |  | Determines how out-of-stock orders are handled for this combination. NoBackorders prevents ordering when stock is zero. Possible values: - `0` - NoBackorders - `1` - AllowQtyBelow0 - `2` - AllowQtyBelow0AndNotifyCustomer |
| `Sku` | `string` |  | yes | The unique SKU (Stock Keeping Unit) for this specific attribute combination. Used for inventory tracking and integration with external systems. |
| `Priority` | `integer` |  |  | The priority/sort order for this combination. Lower values have higher priority and are matched first when determining which combination applies. |
| `StockValue` | `integer` |  |  | The current stock quantity available for this specific combination. |
| `NotifyAdminForQuantityBelow` | `integer` |  |  | Stock quantity threshold below which administrators are notified. |
| `MinimumBasketQuantity` | `integer` |  | yes | The minimum quantity that can be ordered for this combination. Overrides the product-level minimum if set. |
| `MaximumBasketQuantity` | `integer` |  | yes | The maximum quantity that can be ordered for this combination. Overrides the product-level maximum if set. |
| `Published` | `boolean` |  |  | Indicates whether this combination is published and available for ordering. Unpublished combinations are hidden from customers. |
| `MisConfigurations` | [`InfigoApiMisConfig`](infigo-api-schemas.md#infigoapimisconfig)[] |  | yes | This will include the reference/link between this entity and an external system, with management handled by a MIS Plugin. |

### InfigoProductAttributeCombinationRequest

Represents a request to create or update a product attribute combination

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `AttributeCombinationItems` | [`InfigoAttributeCombinationItem`](infigo-api-schemas.md#infigoattributecombinationitem)[] |  | yes | A list of attribute combinations to assign to the product group. On update, an empty list will unassign them all from the group. Also, combinations that are assigned to the product but not provided in the update list will be unassigned. |
| `StockQuantity` | `integer` |  |  | Indicates the stock for the combination |
| `NotifyAdminForQuantityBelow` | `integer` |  |  | Indicates the threshold below which a low-stock email is sent to the store owner |
| `AllowOutOfStockOrders` | [`InfigoBackorderMode`](infigo-api-schemas.md#infigobackordermode) |  |  | Indicates whether customers are allowed to place out of stock orders Possible values: - `0` - NoBackorders - `1` - AllowQtyBelow0 - `2` - AllowQtyBelow0AndNotifyCustomer |
| `MinimumBasketQuantity` | `integer` |  | yes | Indicates the minimum quantity an order can be placed for this combination |
| `MaximumBasketQuantity` | `integer` |  | yes | Indicates the maximum quantity an order can be placed for this combination |
| `Sku` | `string` |  | yes | Indicates the SKU for this combination |
| `Priority` | `integer` |  |  | Indicates the priority of the combination |
| `Published` | `boolean` |  |  | Indicates whether this combination will be published |
| `MisConfigurations` | [`InfigoApiMisConfig`](infigo-api-schemas.md#infigoapimisconfig)[] |  | yes | This will include the reference/link between this entity and an external system, with management handled by a MIS Plugin. |
| `ProductAttributes` | [`InfigoProductAttributeInfo`](infigo-api-schemas.md#infigoproductattributeinfo)[] |  | yes | Product update only: the combination's attributes in the shape the product GET endpoint returns them. Used only when AttributeCombinationItems is empty, so a combination read from GET can be sent back unchanged. |
| `StockValue` | `integer` |  | yes | Product update only: the combination's stock as the product GET endpoint returns it. Used instead of StockQuantity when the combination is given through ProductAttributes. |

### InfigoProductAttributeInfo

Product attribute information model representing a configurable attribute (e.g., size, color, paper type) that customers can select when ordering a product.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Id` | `integer` |  |  | The unique identifier of the product attribute mapping. |
| `Name` | `string` |  | yes | The display name of the attribute shown to customers. |
| `Description` | `string` |  | yes | Additional description or instructions for this attribute. May contain HTML. |
| `AttributeControlType` | [`InfigoAttributeControlType`](infigo-api-schemas.md#infigoattributecontroltype) |  |  | The UI control type used to display this attribute (e.g., dropdown, radio buttons, checkboxes, text box). Possible values: - `1` - DropdownList - Dropdown list allowing single selection from predefined options - `2` - RadioList - Radio button list allowing single selection from predefined options - `3` - Checkboxes - Checkbox list allowing multiple selections from predefined options - `4` - TextBox - Single-line text input field for free-form text entry - `10` - MultilineTextbox - Multi-line text area for longer free-form text entry - `20` - Datepicker - Date picker control for selecting dates - `30` - FileUpload - File upload control for attaching files to the product - `40` - Info - Informational display only, not an input control - `50` - HtmlSchema - HTML schema attribute for structured data - `60` - System - System attribute used internally, not visible in the storefront - `70` - Number - Numeric input field for entering numbers - `999` - Hidden - Hidden attribute used internally by Catfish extension |
| `IsRequired` | `boolean` |  |  | Indicates whether the customer must select a value for this attribute before ordering. |
| `DisplayOrder` | `integer` |  |  | The position of this attribute in the admin attribute list; attributes are returned in this order. |
| `IsHidden` | `boolean` |  |  | Indicates whether this attribute is hidden from customers on the storefront. |
| `ProductAttributeValues` | [`InfigoProductAttributeValueInfo`](infigo-api-schemas.md#infigoproductattributevalueinfo)[] |  | yes | List of available values/options for this attribute. For dropdown or radio attributes, these are the selectable options. |
| `MisConfigurations` | [`InfigoApiMisConfig`](infigo-api-schemas.md#infigoapimisconfig)[] |  | yes | This will include the reference/link between this entity and an external system, with management handled by a MIS Plugin. |

### InfigoProductAttributeRequest

Request model for configuring a product attribute assignment. Extends the base attribute configuration with values and MIS integration settings.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `ProductAttributeValues` | [`InfigoProductAttributeValueRequest`](infigo-api-schemas.md#infigoproductattributevaluerequest)[] |  | yes | A list of product attribute values to assign to product attribute. An empty list will delete the assigned attributes values. |
| `MisConfigurations` | [`InfigoApiMisConfig`](infigo-api-schemas.md#infigoapimisconfig)[] |  | yes | This will include the reference/link between this entity and an external system, with management handled by a MIS Plugin. |
| `Id` | `integer` |  | yes | The ID of the product attribute you want to assign to the product. |
| `Name` | `string` |  | yes | The name of the product attribute. Not mandatory if ID provided |
| `ProductPageLabel` | `string` |  | yes | The label of the product attribute that will be displayed on the product page. Please use "Description" instead of ProductPageLabel(obsolete) to pass the value |
| `IsRequired` | `boolean` |  |  | Indicates whether the product attribute is required. |
| `DisplayOrder` | `integer` |  |  | The display order of the product attribute in the UI. |
| `IsHidden` | `boolean` |  |  | Indicates whether the product attribute is hidden from the UI. |
| `AttributeControlType` | [`InfigoAttributeControlType`](infigo-api-schemas.md#infigoattributecontroltype) |  |  | The UI control type used to render this attribute on the product page (e.g., dropdown list, radio buttons, checkbox, text field). Possible values: - `1` - DropdownList - Dropdown list allowing single selection from predefined options - `2` - RadioList - Radio button list allowing single selection from predefined options - `3` - Checkboxes - Checkbox list allowing multiple selections from predefined options - `4` - TextBox - Single-line text input field for free-form text entry - `10` - MultilineTextbox - Multi-line text area for longer free-form text entry - `20` - Datepicker - Date picker control for selecting dates - `30` - FileUpload - File upload control for attaching files to the product - `40` - Info - Informational display only, not an input control - `50` - HtmlSchema - HTML schema attribute for structured data - `60` - System - System attribute used internally, not visible in the storefront - `70` - Number - Numeric input field for entering numbers - `999` - Hidden - Hidden attribute used internally by Catfish extension |

### InfigoProductAttributeRequestV2

V2 request model for configuring a product attribute assignment. Extends the base attribute configuration with value-level MIS integration support.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `ProductAttributeValues` | [`InfigoProductAttributeValueRequestV2`](infigo-api-schemas.md#infigoproductattributevaluerequestv2)[] |  | yes | List of attribute values with their configurations. Each value represents a selectable option (e.g., 'Red', 'Blue') with individual MIS integration settings. |
| `MisConfigurations` | [`InfigoApiMisConfig`](infigo-api-schemas.md#infigoapimisconfig)[] |  | yes | This will include the reference/link between this entity and an external system, with management handled by a MIS Plugin. |
| `Id` | `integer` |  | yes | The ID of the product attribute you want to assign to the product. |
| `Name` | `string` |  | yes | The name of the product attribute. Not mandatory if ID provided |
| `ProductPageLabel` | `string` |  | yes | The label of the product attribute that will be displayed on the product page. Please use "Description" instead of ProductPageLabel(obsolete) to pass the value |
| `IsRequired` | `boolean` |  |  | Indicates whether the product attribute is required. |
| `DisplayOrder` | `integer` |  |  | The display order of the product attribute in the UI. |
| `IsHidden` | `boolean` |  |  | Indicates whether the product attribute is hidden from the UI. |
| `AttributeControlType` | [`InfigoAttributeControlType`](infigo-api-schemas.md#infigoattributecontroltype) |  |  | The UI control type used to render this attribute on the product page (e.g., dropdown list, radio buttons, checkbox, text field). Possible values: - `1` - DropdownList - Dropdown list allowing single selection from predefined options - `2` - RadioList - Radio button list allowing single selection from predefined options - `3` - Checkboxes - Checkbox list allowing multiple selections from predefined options - `4` - TextBox - Single-line text input field for free-form text entry - `10` - MultilineTextbox - Multi-line text area for longer free-form text entry - `20` - Datepicker - Date picker control for selecting dates - `30` - FileUpload - File upload control for attaching files to the product - `40` - Info - Informational display only, not an input control - `50` - HtmlSchema - HTML schema attribute for structured data - `60` - System - System attribute used internally, not visible in the storefront - `70` - Number - Numeric input field for entering numbers - `999` - Hidden - Hidden attribute used internally by Catfish extension |

### InfigoProductAttributeValue

Selected value for a product attribute.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Id` | `string` |  | yes | Unique identifier of the attribute value. |
| `Content` | `string` |  | yes | The selected value content. |
| `MisConfigurations` | [`InfigoApiMisConfig`](infigo-api-schemas.md#infigoapimisconfig)[] |  | yes | MIS integration mappings for this value. |

### InfigoProductAttributeValueInfo

Product attribute value information representing a selectable option for a product attribute. Contains pricing adjustments and display settings.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Id` | `integer` |  |  | The unique identifier of this attribute value. |
| `Name` | `string` |  | yes | The internal/system name of this attribute value. |
| `FriendlyName` | `string` |  | yes | The customer-facing display name for this option. |
| `HtmlInfo` | `string` |  | yes | HTML content providing additional information about this option. May include images, color swatches, or formatted descriptions. |
| `DisplayOrder` | `integer` |  |  | The sort order for displaying this option among other attribute values. Lower values appear first. |
| `IsPreSelected` | `boolean` |  |  | Indicates whether this option is pre-selected by default when the product loads. |
| `IsDisabled` | `boolean` |  |  | Indicates whether this option is disabled and cannot be selected. Useful for out-of-stock or temporarily unavailable options. |
| `PriceAdjustment` | `number(decimal)` |  |  | The price adjustment applied when this option is selected. Positive values increase the price, negative values decrease it. |
| `PriceAdjustmentType` | `string` |  | yes | The type of price adjustment: 'Absolute' for fixed amount or 'Percentage' for percent of base price. |
| `WeightAdjustment` | `number(decimal)` |  |  | The weight adjustment in the configured weight units when this option is selected. |
| `LengthAdjustment` | `number(decimal)` |  | yes | The length adjustment in configured dimension units when this option is selected. |
| `WidthAdjustment` | `number(decimal)` |  | yes | The width adjustment in configured dimension units when this option is selected. |
| `HeightAdjustment` | `number(decimal)` |  | yes | The height adjustment in configured dimension units when this option is selected. |
| `ProductionOffsetAdjustment` | `integer` |  |  | The adjustment to the product's production time when this value is selected. |
| `MisConfigurations` | [`InfigoApiMisConfig`](infigo-api-schemas.md#infigoapimisconfig)[] |  | yes | This will include the reference/link between this entity and an external system, with management handled by a MIS Plugin. |

### InfigoProductAttributeValuePriceAdjustmentTypeEnum

Type of price adjustment applied to a product attribute value Possible values: - `0` - Percent - Price adjustment as a percentage of the base price - `1` - Absolute - Price adjustment as an absolute fixed amount

Type: `integer` enum: `0`, `1`

### InfigoProductAttributeValueRequest

Request model for a product attribute value. Inherits all properties from BaseProductAttributeValueRequest for defining selectable options like colors, sizes, or finishing types.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Name` | `string` |  | yes | The name of the product attribute value. |
| `FriendlyName` | `string` |  | yes | A user-friendly name for the product attribute value. |
| `HtmlInfo` | `string` |  | yes | HTML content providing additional information about the product attribute value. |
| `DisplayOrder` | `integer` |  |  | The display order of the product attribute value in the UI. |
| `IsDisabled` | `boolean` |  |  | Indicates whether the product attribute value is disabled and should not be available for selection. |
| `IsPreselected` | `boolean` |  |  | Indicates whether the product attribute value is selected by default. |
| `ProductionOffsetAdjustment` | `integer` |  |  | The adjustment to the product's production time when this value is selected. |
| `PriceAdjustment` | `number(decimal)` |  |  | The price adjustment applied to the product's base price when this value is selected. |
| `WeightAdjustment` | `number(decimal)` |  |  | The weight adjustment applied to the product when this value is selected. |
| `WidthAdjustment` | `number(decimal)` |  |  | The adjustment applied to the product's width when this value is selected. |
| `HeightAdjustment` | `number(decimal)` |  |  | The adjustment applied to the product's height when this value is selected. |
| `LengthAdjustment` | `number(decimal)` |  |  | The adjustment applied to the product's length when this value is selected. |
| `PriceAdjustmentType` | [`InfigoProductAttributeValuePriceAdjustmentTypeEnum`](infigo-api-schemas.md#infigoproductattributevaluepriceadjustmenttypeenum) |  |  | The type of price adjustment applied, indicating whether it's an absolute value or a percentage. Possible values: - `0` - Percent - Price adjustment as a percentage of the base price - `1` - Absolute - Price adjustment as an absolute fixed amount |

### InfigoProductAttributeValueRequestV2

V2 request model for a product attribute value with MIS integration support. Extends base value configuration with value-specific MIS external references.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `MisConfigurations` | [`InfigoApiMisConfig`](infigo-api-schemas.md#infigoapimisconfig)[] |  | yes | This will include the reference/link between this entity and an external system, with management handled by a MIS Plugin. |
| `Name` | `string` |  | yes | The name of the product attribute value. |
| `FriendlyName` | `string` |  | yes | A user-friendly name for the product attribute value. |
| `HtmlInfo` | `string` |  | yes | HTML content providing additional information about the product attribute value. |
| `DisplayOrder` | `integer` |  |  | The display order of the product attribute value in the UI. |
| `IsDisabled` | `boolean` |  |  | Indicates whether the product attribute value is disabled and should not be available for selection. |
| `IsPreselected` | `boolean` |  |  | Indicates whether the product attribute value is selected by default. |
| `ProductionOffsetAdjustment` | `integer` |  |  | The adjustment to the product's production time when this value is selected. |
| `PriceAdjustment` | `number(decimal)` |  |  | The price adjustment applied to the product's base price when this value is selected. |
| `WeightAdjustment` | `number(decimal)` |  |  | The weight adjustment applied to the product when this value is selected. |
| `WidthAdjustment` | `number(decimal)` |  |  | The adjustment applied to the product's width when this value is selected. |
| `HeightAdjustment` | `number(decimal)` |  |  | The adjustment applied to the product's height when this value is selected. |
| `LengthAdjustment` | `number(decimal)` |  |  | The adjustment applied to the product's length when this value is selected. |
| `PriceAdjustmentType` | [`InfigoProductAttributeValuePriceAdjustmentTypeEnum`](infigo-api-schemas.md#infigoproductattributevaluepriceadjustmenttypeenum) |  |  | The type of price adjustment applied, indicating whether it's an absolute value or a percentage. Possible values: - `0` - Percent - Price adjustment as a percentage of the base price - `1` - Absolute - Price adjustment as an absolute fixed amount |

### InfigoProductGroupAttributeCombination

Base model for product attribute combinations (variants). Represents a specific combination of attribute values with its own SKU, stock level, and settings.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Id` | `integer` |  |  | The unique identifier of this attribute combination. |
| `ProductAttributes` | [`InfigoProductAttributeInfo`](infigo-api-schemas.md#infigoproductattributeinfo)[] |  | yes | The list of product attributes with their selected values that define this combination. |
| `AllowOutOfStockOrders` | [`InfigoBackorderMode`](infigo-api-schemas.md#infigobackordermode) |  |  | Determines how out-of-stock orders are handled for this combination. NoBackorders prevents ordering when stock is zero. Possible values: - `0` - NoBackorders - `1` - AllowQtyBelow0 - `2` - AllowQtyBelow0AndNotifyCustomer |
| `Sku` | `string` |  | yes | The unique SKU (Stock Keeping Unit) for this specific attribute combination. Used for inventory tracking and integration with external systems. |
| `Priority` | `integer` |  |  | The priority/sort order for this combination. Lower values have higher priority and are matched first when determining which combination applies. |
| `StockValue` | `integer` |  |  | The current stock quantity available for this specific combination. |
| `NotifyAdminForQuantityBelow` | `integer` |  |  | Stock quantity threshold below which administrators are notified. |
| `MinimumBasketQuantity` | `integer` |  | yes | The minimum quantity that can be ordered for this combination. Overrides the product-level minimum if set. |
| `MaximumBasketQuantity` | `integer` |  | yes | The maximum quantity that can be ordered for this combination. Overrides the product-level maximum if set. |
| `Published` | `boolean` |  |  | Indicates whether this combination is published and available for ordering. Unpublished combinations are hidden from customers. |
| `MisConfigurations` | [`InfigoApiMisConfig`](infigo-api-schemas.md#infigoapimisconfig)[] |  | yes | This will include the reference/link between this entity and an external system, with management handled by a MIS Plugin. |

### InfigoProductGroupAttributeRequest

Base request model for product attribute configuration. Contains common properties for assigning and configuring product attributes like size, color, or material options.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `ProductAttributeValues` | [`InfigoProductGroupAttributeValueRequest`](infigo-api-schemas.md#infigoproductgroupattributevaluerequest)[] |  | yes | A list of product attribute values to assign to product attribute. An empty list will delete the assigned attributes values. |
| `MisConfigurations` | [`InfigoApiMisConfig`](infigo-api-schemas.md#infigoapimisconfig)[] |  | yes | This will include the reference/link between this entity and an external system, with management handled by a MIS Plugin. |
| `Id` | `integer` |  | yes | The ID of the product attribute you want to assign to the product. |
| `Name` | `string` |  | yes | The name of the product attribute. Not mandatory if ID provided |
| `ProductPageLabel` | `string` |  | yes | The label of the product attribute that will be displayed on the product page. Please use "Description" instead of ProductPageLabel(obsolete) to pass the value |
| `IsRequired` | `boolean` |  |  | Indicates whether the product attribute is required. |
| `DisplayOrder` | `integer` |  |  | The display order of the product attribute in the UI. |
| `IsHidden` | `boolean` |  |  | Indicates whether the product attribute is hidden from the UI. |
| `AttributeControlType` | [`InfigoAttributeControlType`](infigo-api-schemas.md#infigoattributecontroltype) |  |  | The UI control type used to render this attribute on the product page (e.g., dropdown list, radio buttons, checkbox, text field). Possible values: - `1` - DropdownList - Dropdown list allowing single selection from predefined options - `2` - RadioList - Radio button list allowing single selection from predefined options - `3` - Checkboxes - Checkbox list allowing multiple selections from predefined options - `4` - TextBox - Single-line text input field for free-form text entry - `10` - MultilineTextbox - Multi-line text area for longer free-form text entry - `20` - Datepicker - Date picker control for selecting dates - `30` - FileUpload - File upload control for attaching files to the product - `40` - Info - Informational display only, not an input control - `50` - HtmlSchema - HTML schema attribute for structured data - `60` - System - System attribute used internally, not visible in the storefront - `70` - Number - Numeric input field for entering numbers - `999` - Hidden - Hidden attribute used internally by Catfish extension |

### InfigoProductGroupAttributeValueRequest

Represents a request to set an attribute value for a product group, with optional MIS configurations.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `MisConfigurations` | [`InfigoApiMisConfig`](infigo-api-schemas.md#infigoapimisconfig)[] |  | yes | MIS (Management Information System) configuration settings for this attribute value. |
| `Name` | `string` |  | yes | The name of the product attribute value. |
| `FriendlyName` | `string` |  | yes | A user-friendly name for the product attribute value. |
| `HtmlInfo` | `string` |  | yes | HTML content providing additional information about the product attribute value. |
| `DisplayOrder` | `integer` |  |  | The display order of the product attribute value in the UI. |
| `IsDisabled` | `boolean` |  |  | Indicates whether the product attribute value is disabled and should not be available for selection. |
| `IsPreselected` | `boolean` |  |  | Indicates whether the product attribute value is selected by default. |
| `ProductionOffsetAdjustment` | `integer` |  |  | The adjustment to the product's production time when this value is selected. |
| `PriceAdjustment` | `number(decimal)` |  |  | The price adjustment applied to the product's base price when this value is selected. |
| `WeightAdjustment` | `number(decimal)` |  |  | The weight adjustment applied to the product when this value is selected. |
| `WidthAdjustment` | `number(decimal)` |  |  | The adjustment applied to the product's width when this value is selected. |
| `HeightAdjustment` | `number(decimal)` |  |  | The adjustment applied to the product's height when this value is selected. |
| `LengthAdjustment` | `number(decimal)` |  |  | The adjustment applied to the product's length when this value is selected. |
| `PriceAdjustmentType` | [`InfigoProductAttributeValuePriceAdjustmentTypeEnum`](infigo-api-schemas.md#infigoproductattributevaluepriceadjustmenttypeenum) |  |  | The type of price adjustment applied, indicating whether it's an absolute value or a percentage. Possible values: - `0` - Percent - Price adjustment as a percentage of the base price - `1` - Absolute - Price adjustment as an absolute fixed amount |

### InfigoProductInfo

Product information response model returned by catalog search and product detail endpoints. Contains core product data including pricing, stock, descriptions, and specification attributes.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `ShortDescription` | `string` |  | yes | A brief summary description of the product, typically displayed in product listings and search results. Should be concise and highlight key product features. |
| `SpecificationAttributes` | [`InfigoProductSpecificationAttributeInfo`](infigo-api-schemas.md#infigoproductspecificationattributeinfo)[] |  | yes | List of specification attributes associated with this product. Specification attributes provide detailed product specifications like dimensions, weight, material, etc. for comparison shopping. |
| `Id` | `integer` |  |  | Unique identifier of the product. |
| `Name` | `string` |  | yes | Display name of the product. |
| `LongDescription` | `string` |  | yes | Full description of the product shown on its detail page. |
| `Type` | [`InfigoItemType`](infigo-api-schemas.md#infigoitemtype) |  |  | Item type of the product, determining its production and personalisation workflow. Possible values: - `10` - Normal - A standard product with no special production workflow. - `20` - Variable - A variable-data product configured through selectable attribute options. - `30` - Static - A static product with no personalisation or online editing. - `40` - MultiPart - A multi-part product composed of several constituent parts. - `50` - Dynamic - A dynamic product personalised through the online editor. - `60` - Sms - An SMS product type. - `70` - Symphony - A Symphony dynamic-editor product. - `80` - Custom - A custom product type with bespoke handling. |
| `Price` | `number(decimal)` |  |  | Base selling price of the product. |
| `StockValue` | `integer` |  |  | Current quantity of the product in stock. |
| `Sku` | `string` |  | yes | Stock keeping unit code identifying the product. |
| `OrderPackQuantity` | `integer` |  |  | Quantity increment customers must order in. |
| `QuantitySelectorMode` | [`InfigoApiQuantitySelectorMode`](infigo-api-schemas.md#infigoapiquantityselectormode) |  |  | Determines how the quantity selector is presented on the storefront. Possible values: - `0` - Units - Select quantity as individual units (1, 2, 3, etc.). - `1` - Packs - Select quantity as packs; each pack contains OrderPackQuantity units. |
| `PreviewUrls` | `string`[] |  | yes | URLs of preview images for the product. |
| `ThumbnailUrls` | `string`[] |  | yes | URLs of thumbnail images for the product. |
| `Tags` | `string`[] |  | yes | Tags associated with the product for search and categorisation. |
| `IsShippingEnabled` | `boolean` |  |  | Indicates whether the product requires shipping. |
| `ProductAttributes` | [`InfigoProductAttributeInfo`](infigo-api-schemas.md#infigoproductattributeinfo)[] |  | yes | Selectable attributes defined for the product. |
| `AttributeCombinations` | [`InfigoProductAttributeCombination`](infigo-api-schemas.md#infigoproductattributecombination)[] |  | yes | Attribute combinations configured for the product, each with its own price and stock overrides. |
| `MisConfigurations` | [`InfigoApiMisConfig`](infigo-api-schemas.md#infigoapimisconfig)[] |  | yes | This will include the reference/link between this entity and an external system, with management handled by a MIS Plugin. |
| `ManageInventoryMethod` | [`InfigoManageInventoryMethod`](infigo-api-schemas.md#infigomanageinventorymethod) |  |  | Determines how stock is tracked for the product. Possible values: - `0` - DontManageStock - `1` - ManageStock - `2` - ManageStockByAttributes |
| `DisplayStockAvailability` | `boolean` |  |  | Indicates whether stock availability is shown to customers. |
| `DisplayStockQuantity` | `boolean` |  |  | Indicates whether the exact stock quantity is shown to customers. |
| `MinStockQuantity` | `integer` |  |  | Minimum stock quantity threshold used for stock-related notifications. |
| `LowStockActivity` | [`InfigoLowStockActivity`](infigo-api-schemas.md#infigolowstockactivity) |  |  | Action taken when stock falls below the minimum quantity. Possible values: - `0` - Nothing - Take no action when stock runs low. - `1` - EnableOrDisableBuyButton - Enable or disable the buy button based on stock availability. - `2` - PublishOrUnpublish - Publish or unpublish the product based on stock availability. - `3` - OnlyDisableBuyButton - Disable the buy button when stock runs low. - `4` - OnlyUnpublish - Unpublish the product when stock runs low. |
| `NotifyAdminForQuantityBelow` | `integer` |  |  | Stock quantity threshold below which administrators are notified. |
| `BackorderMode` | [`InfigoBackorderMode`](infigo-api-schemas.md#infigobackordermode) |  |  | Determines whether the product can be ordered when out of stock. Possible values: - `0` - NoBackorders - `1` - AllowQtyBelow0 - `2` - AllowQtyBelow0AndNotifyCustomer |
| `AllowBackInStockSubscriptions` | `boolean` |  |  | Indicates whether customers can subscribe to be notified when the product is back in stock. |
| `OldPrice` | `number(decimal)` |  |  | Previous price of the product, shown struck-through for comparison. |
| `ProductCost` | `number(decimal)` |  |  | Internal cost of the product, not shown to customers. |
| `OrderProcessingFee` | `number(decimal)` |  |  | Order fee charged once per order when this product is in the cart. When several products define one, only the highest is applied. Interpreted according to OrderProcessingFeeType. Applied only when per-product fees are enabled in the order settings. |
| `OrderProcessingFeeType` | [`InfigoApiOrderProcessingFeeType`](infigo-api-schemas.md#infigoapiorderprocessingfeetype) |  |  | How OrderProcessingFee is calculated: a fixed amount, a percentage of the order subtotal, or a percentage of the order total. Possible values: - `0` - Absolute - Fixed amount in the store currency. - `1` - Percent - Percentage of the order subtotal. - `2` - PercentOfOrderTotal - Percentage of the order total, excluding the order fee itself. |
| `OrderLineHandlingFee` | `number(decimal)` |  |  | Job fee charged once for each order line of this product. Applied only when per-product fees are enabled in the order settings. |
| `ProductHandlingFee` | `number(decimal)` |  |  | Product fee charged once per order for this product, however many lines it occupies. Applied only when per-product fees are enabled in the order settings. |
| `SpecialPrice` | `number(decimal)` |  | yes | Discounted price applied during the special price period. |
| `SpecialPriceStartDateTimeUtc` | `string(date-time)` |  | yes | UTC date and time the special price becomes active. |
| `SpecialPriceEndDateTimeUtc` | `string(date-time)` |  | yes | UTC date and time the special price expires. |
| `CallForPrice` | `boolean` |  |  | Indicates the price is hidden and customers must contact the store for pricing. |
| `CustomerEntersPrice` | `boolean` |  |  | Indicates whether the customer can enter their own price for the product. |
| `MinimumCustomerEnteredPrice` | `number(decimal)` |  |  | Minimum price a customer may enter when CustomerEntersPrice is enabled. |
| `MaximumCustomerEnteredPrice` | `number(decimal)` |  |  | Maximum price a customer may enter when CustomerEntersPrice is enabled. |
| `DisableBuyButton` | `boolean` |  |  | Indicates whether the Add to Cart button is disabled for the product. |
| `DisableWishlistButton` | `boolean` |  |  | Indicates whether the Add to Wishlist button is disabled for the product. |
| `RequiresQuote` | `boolean` |  |  | Indicates whether the product requires a quote instead of direct purchase. |
| `IsFreeShipping` | `boolean` |  |  | Indicates whether the product ships free of charge. |
| `AdditionalShippingCharge` | `number(decimal)` |  |  | Additional shipping charge applied to the product. |
| `AdditionalShippingChargeType` | [`InfigoAdditionalShippingChargeType`](infigo-api-schemas.md#infigoadditionalshippingchargetype) |  |  | Determines how the additional shipping charge is calculated. Possible values: - `0` - PerUnit - Apply the additional shipping charge per unit (multiplied by quantity). - `1` - PerOrderLine - Apply the additional shipping charge once per order line regardless of quantity. |
| `Weight` | `number(decimal)` |  |  | Weight of the product, used for shipping calculations. |
| `Length` | `number(decimal)` |  |  | Length of the product, used for shipping calculations. |
| `Width` | `number(decimal)` |  |  | Width of the product, used for shipping calculations. |
| `Height` | `number(decimal)` |  |  | Height of the product, used for shipping calculations. |
| `UseMultiTierSpread` | `boolean` |  |  | Indicates whether multi-tier pricing spreads across order quantity. |
| `UseInterpolationForTierPricing` | `boolean` |  |  | Indicates whether tier pricing is interpolated between defined price tiers. |
| `ShareTiersOnCart` | [`InfigoShareTiersEnum`](infigo-api-schemas.md#infigosharetiersenum) |  |  | Determines whether tier pricing is shared across cart items. Possible values: - `0` - NoShare - `1` - SameProducts - `2` - SameProductsAndAttributes - `3` - SameProductsAndSelectedAttributes |
| `IsTaxExempt` | `boolean` |  |  | Indicates whether the product is exempt from tax. |
| `TaxCategoryIds` | `integer`[] |  | yes | Identifiers of the tax categories applied to the product. |
| `DisplayOrder` | `integer` |  |  | Sort order used when displaying the product in lists. |
| `EnableDeliveryCountdown` | `boolean` |  |  | Indicates whether a delivery countdown timer is shown for the product. |
| `IsDownload` | `boolean` |  |  | Indicates whether the product is a downloadable item. |
| `UnlimitedDownloads` | `boolean` |  |  | Indicates whether the customer may download the product an unlimited number of times. |
| `MaxNumberOfDownloads` | `integer` |  |  | Maximum number of times the product may be downloaded. |
| `DownloadExpirationDays` | `integer` |  | yes | Number of days after purchase the download remains available. |
| `DownloadActivationType` | [`InfigoDownloadActivationType`](infigo-api-schemas.md#infigodownloadactivationtype) |  |  | Determines when the download is activated for the customer. Possible values: - `1` - WhenOrderIsPaid - Activate the download once the order has been paid. - `10` - Manually - Activate the download manually by an administrator. |
| `HasSampleDownload` | `boolean` |  |  | Indicates whether a sample download is available for the product. |
| `HasUserAgreement` | `boolean` |  |  | Indicates whether the customer must accept a user agreement before downloading. |
| `UserAgreementText` | `string` |  | yes | Text of the user agreement shown before download. |
| `IsRecurring` | `boolean` |  |  | Indicates whether the product is a recurring/subscription product. |
| `RecurringCycleLength` | `integer` |  |  | Length of each recurring billing cycle. |
| `RecurringCyclePeriod` | [`InfigoRecurringProductCyclePeriod`](infigo-api-schemas.md#infigorecurringproductcycleperiod) |  |  | Unit of time used for the recurring billing cycle. Possible values: - `0` - Days - The recurring cycle is measured in days. - `10` - Weeks - The recurring cycle is measured in weeks. - `20` - Months - The recurring cycle is measured in months. - `30` - Years - The recurring cycle is measured in years. |
| `RecurringTotalCycles` | `integer` |  |  | Total number of recurring billing cycles. |
| `IsGiftCard` | `boolean` |  |  | Indicates whether the product is a gift card. |
| `GiftCardType` | [`InfigoGiftCardType`](infigo-api-schemas.md#infigogiftcardtype) |  |  | Determines whether the gift card is sent to a single recipient or multiple recipients. Possible values: - `0` - Virtual - A virtual gift card delivered electronically. - `1` - Physical - A physical gift card shipped to the customer. |
| `IsPrepayProduct` | `boolean` |  | yes | Indicates whether the product requires prepayment. |
| `PrepayAmount` | `number(decimal)` |  | yes | Amount required as prepayment for the product. |
| `Published` | `boolean` |  |  | Indicates whether the product is published and visible on the storefront. |
| `ShowOnHomePage` | `boolean` |  |  | Indicates whether the product is featured on the home page. |
| `HomePageProductOrder` | `integer` |  | yes | Sort order used when displaying the product on the home page. |
| `ShowProductInSearch` | `boolean` |  |  | Indicates whether the product appears in search results. |
| `AllowToUseProductWhereNotSearchable` | `boolean` |  |  | Indicates whether the product can be used elsewhere even when excluded from search. |
| `AllowCustomerReviews` | `boolean` |  |  | Indicates whether customers can leave reviews for the product. |
| `RequestPriceOnLandingPage` | `boolean` |  |  | Indicates whether the landing page prompts customers to request a price. |
| `RequiresApproval` | `boolean` |  |  | Indicates whether orders for the product require approval before processing. |
| `AdditionalDescription` | `string` |  | yes | Supplementary description text shown alongside the main product description. |
| `AdditionalTabText` | `string` |  | yes | Text shown in an additional custom tab on the product page. |
| `TeaserDetails` | `string` |  | yes | Short teaser text summarising the product. |
| `SearchTerms` | `string` |  | yes | Additional search terms used to help customers find the product. |
| `EmbedVideoCode` | `string` |  | yes | Embed code for a video shown on the product page. |
| `Preview360` | `string` |  | yes | URL or reference to a 360-degree preview of the product. |

### InfigoProductInfoV2

Extended product information model (V2) with additional properties for advanced product management. Includes scheduling, quantity controls, tier pricing, and variable data support.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Description` | `string` |  | yes | The full HTML description of the product displayed on the product detail page. |
| `AdminComment` | `string` |  | yes | Internal administrative comment for this product. Not visible to customers, used for internal notes and communication between administrators. |
| `CategoryIds` | `integer`[] |  | yes | List of category IDs this product belongs to. A product can be assigned to multiple categories. |
| `AvailableStartDateTimeUtc` | `string(date-time)` |  | yes | The UTC date and time when this product becomes available for purchase. If set, the product is hidden until this date. |
| `AvailableEndDateTimeUtc` | `string(date-time)` |  | yes | The UTC date and time when this product is no longer available for purchase. If set, the product becomes hidden after this date. |
| `SkipProductDetails` | `boolean` |  |  | When true, customers are taken directly to the editor/cart without showing the product details page. Useful for simple products. |
| `DefaultBasketQuantity` | `integer` |  |  | The default quantity pre-filled in the quantity selector when adding to basket. |
| `MinimumBasketQuantity` | `integer` |  |  | The minimum quantity that can be ordered for this product. Customers cannot add less than this amount to their basket. |
| `MaximumBasketQuantity` | `integer` |  |  | The maximum quantity that can be ordered for this product in a single order. Set to 0 for unlimited. |
| `HasQuantityBasedPricing` | `boolean` |  |  | Indicates whether this product uses quantity-based tier pricing. When true, price decreases as quantity increases based on TierPrices. |
| `ShowOrderlineTotal` | `boolean` |  |  | When true, displays the total line item cost in the order interface. Useful for products where per-unit pricing might be confusing. |
| `TierPrices` | [`InfigoApiTierPrice`](infigo-api-schemas.md#infigoapitierprice)[] |  | yes | List of tier pricing entries defining price breaks at different quantities. Only applicable when HasQuantityBasedPricing is true. |
| `ProductGroupId` | `integer` |  | yes | The ID of the product group this product belongs to. Product groups enable bundling and related product features. |
| `SpecificationAttributes` | [`InfigoProductSpecificationAttributeInfoV2`](infigo-api-schemas.md#infigoproductspecificationattributeinfov2)[] |  | yes | List of specification attributes for this product. Specification attributes display as a structured data table on the product page. |
| `Variables` | [`InfigoApiVariableSet_1_BaseApiVariableItem`](infigo-api-schemas.md#infigoapivariableset_1_baseapivariableitem)[] |  | yes | List of variable sets defining personalization fields available in the editor. Each variable set contains input fields customers can customize. |
| `PricingScript` | [`InfigoPricingScriptInfo`](infigo-api-schemas.md#infigopricingscriptinfo) |  | yes | The pricing script attached to this product, if any. |
| `Id` | `integer` |  |  | Unique identifier of the product. |
| `Name` | `string` |  | yes | Display name of the product. |
| `LongDescription` | `string` |  | yes | Full description of the product shown on its detail page. |
| `Type` | [`InfigoItemType`](infigo-api-schemas.md#infigoitemtype) |  |  | Item type of the product, determining its production and personalisation workflow. Possible values: - `10` - Normal - A standard product with no special production workflow. - `20` - Variable - A variable-data product configured through selectable attribute options. - `30` - Static - A static product with no personalisation or online editing. - `40` - MultiPart - A multi-part product composed of several constituent parts. - `50` - Dynamic - A dynamic product personalised through the online editor. - `60` - Sms - An SMS product type. - `70` - Symphony - A Symphony dynamic-editor product. - `80` - Custom - A custom product type with bespoke handling. |
| `Price` | `number(decimal)` |  |  | Base selling price of the product. |
| `StockValue` | `integer` |  |  | Current quantity of the product in stock. |
| `Sku` | `string` |  | yes | Stock keeping unit code identifying the product. |
| `OrderPackQuantity` | `integer` |  |  | Quantity increment customers must order in. |
| `QuantitySelectorMode` | [`InfigoApiQuantitySelectorMode`](infigo-api-schemas.md#infigoapiquantityselectormode) |  |  | Determines how the quantity selector is presented on the storefront. Possible values: - `0` - Units - Select quantity as individual units (1, 2, 3, etc.). - `1` - Packs - Select quantity as packs; each pack contains OrderPackQuantity units. |
| `PreviewUrls` | `string`[] |  | yes | URLs of preview images for the product. |
| `ThumbnailUrls` | `string`[] |  | yes | URLs of thumbnail images for the product. |
| `Tags` | `string`[] |  | yes | Tags associated with the product for search and categorisation. |
| `IsShippingEnabled` | `boolean` |  |  | Indicates whether the product requires shipping. |
| `ProductAttributes` | [`InfigoProductAttributeInfo`](infigo-api-schemas.md#infigoproductattributeinfo)[] |  | yes | Selectable attributes defined for the product. |
| `AttributeCombinations` | [`InfigoProductAttributeCombination`](infigo-api-schemas.md#infigoproductattributecombination)[] |  | yes | Attribute combinations configured for the product, each with its own price and stock overrides. |
| `MisConfigurations` | [`InfigoApiMisConfig`](infigo-api-schemas.md#infigoapimisconfig)[] |  | yes | This will include the reference/link between this entity and an external system, with management handled by a MIS Plugin. |
| `ManageInventoryMethod` | [`InfigoManageInventoryMethod`](infigo-api-schemas.md#infigomanageinventorymethod) |  |  | Determines how stock is tracked for the product. Possible values: - `0` - DontManageStock - `1` - ManageStock - `2` - ManageStockByAttributes |
| `DisplayStockAvailability` | `boolean` |  |  | Indicates whether stock availability is shown to customers. |
| `DisplayStockQuantity` | `boolean` |  |  | Indicates whether the exact stock quantity is shown to customers. |
| `MinStockQuantity` | `integer` |  |  | Minimum stock quantity threshold used for stock-related notifications. |
| `LowStockActivity` | [`InfigoLowStockActivity`](infigo-api-schemas.md#infigolowstockactivity) |  |  | Action taken when stock falls below the minimum quantity. Possible values: - `0` - Nothing - Take no action when stock runs low. - `1` - EnableOrDisableBuyButton - Enable or disable the buy button based on stock availability. - `2` - PublishOrUnpublish - Publish or unpublish the product based on stock availability. - `3` - OnlyDisableBuyButton - Disable the buy button when stock runs low. - `4` - OnlyUnpublish - Unpublish the product when stock runs low. |
| `NotifyAdminForQuantityBelow` | `integer` |  |  | Stock quantity threshold below which administrators are notified. |
| `BackorderMode` | [`InfigoBackorderMode`](infigo-api-schemas.md#infigobackordermode) |  |  | Determines whether the product can be ordered when out of stock. Possible values: - `0` - NoBackorders - `1` - AllowQtyBelow0 - `2` - AllowQtyBelow0AndNotifyCustomer |
| `AllowBackInStockSubscriptions` | `boolean` |  |  | Indicates whether customers can subscribe to be notified when the product is back in stock. |
| `OldPrice` | `number(decimal)` |  |  | Previous price of the product, shown struck-through for comparison. |
| `ProductCost` | `number(decimal)` |  |  | Internal cost of the product, not shown to customers. |
| `OrderProcessingFee` | `number(decimal)` |  |  | Order fee charged once per order when this product is in the cart. When several products define one, only the highest is applied. Interpreted according to OrderProcessingFeeType. Applied only when per-product fees are enabled in the order settings. |
| `OrderProcessingFeeType` | [`InfigoApiOrderProcessingFeeType`](infigo-api-schemas.md#infigoapiorderprocessingfeetype) |  |  | How OrderProcessingFee is calculated: a fixed amount, a percentage of the order subtotal, or a percentage of the order total. Possible values: - `0` - Absolute - Fixed amount in the store currency. - `1` - Percent - Percentage of the order subtotal. - `2` - PercentOfOrderTotal - Percentage of the order total, excluding the order fee itself. |
| `OrderLineHandlingFee` | `number(decimal)` |  |  | Job fee charged once for each order line of this product. Applied only when per-product fees are enabled in the order settings. |
| `ProductHandlingFee` | `number(decimal)` |  |  | Product fee charged once per order for this product, however many lines it occupies. Applied only when per-product fees are enabled in the order settings. |
| `SpecialPrice` | `number(decimal)` |  | yes | Discounted price applied during the special price period. |
| `SpecialPriceStartDateTimeUtc` | `string(date-time)` |  | yes | UTC date and time the special price becomes active. |
| `SpecialPriceEndDateTimeUtc` | `string(date-time)` |  | yes | UTC date and time the special price expires. |
| `CallForPrice` | `boolean` |  |  | Indicates the price is hidden and customers must contact the store for pricing. |
| `CustomerEntersPrice` | `boolean` |  |  | Indicates whether the customer can enter their own price for the product. |
| `MinimumCustomerEnteredPrice` | `number(decimal)` |  |  | Minimum price a customer may enter when CustomerEntersPrice is enabled. |
| `MaximumCustomerEnteredPrice` | `number(decimal)` |  |  | Maximum price a customer may enter when CustomerEntersPrice is enabled. |
| `DisableBuyButton` | `boolean` |  |  | Indicates whether the Add to Cart button is disabled for the product. |
| `DisableWishlistButton` | `boolean` |  |  | Indicates whether the Add to Wishlist button is disabled for the product. |
| `RequiresQuote` | `boolean` |  |  | Indicates whether the product requires a quote instead of direct purchase. |
| `IsFreeShipping` | `boolean` |  |  | Indicates whether the product ships free of charge. |
| `AdditionalShippingCharge` | `number(decimal)` |  |  | Additional shipping charge applied to the product. |
| `AdditionalShippingChargeType` | [`InfigoAdditionalShippingChargeType`](infigo-api-schemas.md#infigoadditionalshippingchargetype) |  |  | Determines how the additional shipping charge is calculated. Possible values: - `0` - PerUnit - Apply the additional shipping charge per unit (multiplied by quantity). - `1` - PerOrderLine - Apply the additional shipping charge once per order line regardless of quantity. |
| `Weight` | `number(decimal)` |  |  | Weight of the product, used for shipping calculations. |
| `Length` | `number(decimal)` |  |  | Length of the product, used for shipping calculations. |
| `Width` | `number(decimal)` |  |  | Width of the product, used for shipping calculations. |
| `Height` | `number(decimal)` |  |  | Height of the product, used for shipping calculations. |
| `UseMultiTierSpread` | `boolean` |  |  | Indicates whether multi-tier pricing spreads across order quantity. |
| `UseInterpolationForTierPricing` | `boolean` |  |  | Indicates whether tier pricing is interpolated between defined price tiers. |
| `ShareTiersOnCart` | [`InfigoShareTiersEnum`](infigo-api-schemas.md#infigosharetiersenum) |  |  | Determines whether tier pricing is shared across cart items. Possible values: - `0` - NoShare - `1` - SameProducts - `2` - SameProductsAndAttributes - `3` - SameProductsAndSelectedAttributes |
| `IsTaxExempt` | `boolean` |  |  | Indicates whether the product is exempt from tax. |
| `TaxCategoryIds` | `integer`[] |  | yes | Identifiers of the tax categories applied to the product. |
| `DisplayOrder` | `integer` |  |  | Sort order used when displaying the product in lists. |
| `EnableDeliveryCountdown` | `boolean` |  |  | Indicates whether a delivery countdown timer is shown for the product. |
| `IsDownload` | `boolean` |  |  | Indicates whether the product is a downloadable item. |
| `UnlimitedDownloads` | `boolean` |  |  | Indicates whether the customer may download the product an unlimited number of times. |
| `MaxNumberOfDownloads` | `integer` |  |  | Maximum number of times the product may be downloaded. |
| `DownloadExpirationDays` | `integer` |  | yes | Number of days after purchase the download remains available. |
| `DownloadActivationType` | [`InfigoDownloadActivationType`](infigo-api-schemas.md#infigodownloadactivationtype) |  |  | Determines when the download is activated for the customer. Possible values: - `1` - WhenOrderIsPaid - Activate the download once the order has been paid. - `10` - Manually - Activate the download manually by an administrator. |
| `HasSampleDownload` | `boolean` |  |  | Indicates whether a sample download is available for the product. |
| `HasUserAgreement` | `boolean` |  |  | Indicates whether the customer must accept a user agreement before downloading. |
| `UserAgreementText` | `string` |  | yes | Text of the user agreement shown before download. |
| `IsRecurring` | `boolean` |  |  | Indicates whether the product is a recurring/subscription product. |
| `RecurringCycleLength` | `integer` |  |  | Length of each recurring billing cycle. |
| `RecurringCyclePeriod` | [`InfigoRecurringProductCyclePeriod`](infigo-api-schemas.md#infigorecurringproductcycleperiod) |  |  | Unit of time used for the recurring billing cycle. Possible values: - `0` - Days - The recurring cycle is measured in days. - `10` - Weeks - The recurring cycle is measured in weeks. - `20` - Months - The recurring cycle is measured in months. - `30` - Years - The recurring cycle is measured in years. |
| `RecurringTotalCycles` | `integer` |  |  | Total number of recurring billing cycles. |
| `IsGiftCard` | `boolean` |  |  | Indicates whether the product is a gift card. |
| `GiftCardType` | [`InfigoGiftCardType`](infigo-api-schemas.md#infigogiftcardtype) |  |  | Determines whether the gift card is sent to a single recipient or multiple recipients. Possible values: - `0` - Virtual - A virtual gift card delivered electronically. - `1` - Physical - A physical gift card shipped to the customer. |
| `IsPrepayProduct` | `boolean` |  | yes | Indicates whether the product requires prepayment. |
| `PrepayAmount` | `number(decimal)` |  | yes | Amount required as prepayment for the product. |
| `Published` | `boolean` |  |  | Indicates whether the product is published and visible on the storefront. |
| `ShowOnHomePage` | `boolean` |  |  | Indicates whether the product is featured on the home page. |
| `HomePageProductOrder` | `integer` |  | yes | Sort order used when displaying the product on the home page. |
| `ShowProductInSearch` | `boolean` |  |  | Indicates whether the product appears in search results. |
| `AllowToUseProductWhereNotSearchable` | `boolean` |  |  | Indicates whether the product can be used elsewhere even when excluded from search. |
| `AllowCustomerReviews` | `boolean` |  |  | Indicates whether customers can leave reviews for the product. |
| `RequestPriceOnLandingPage` | `boolean` |  |  | Indicates whether the landing page prompts customers to request a price. |
| `RequiresApproval` | `boolean` |  |  | Indicates whether orders for the product require approval before processing. |
| `AdditionalDescription` | `string` |  | yes | Supplementary description text shown alongside the main product description. |
| `AdditionalTabText` | `string` |  | yes | Text shown in an additional custom tab on the product page. |
| `TeaserDetails` | `string` |  | yes | Short teaser text summarising the product. |
| `SearchTerms` | `string` |  | yes | Additional search terms used to help customers find the product. |
| `EmbedVideoCode` | `string` |  | yes | Embed code for a video shown on the product page. |
| `Preview360` | `string` |  | yes | URL or reference to a 360-degree preview of the product. |

### InfigoProductSortingEnumString

Represents the field by which products can be sorted Possible values: - `Position` - Sort by display order position - `Name` - Sort by product name alphabetically - `Price` - Sort by product price - `CreatedOn` - Sort by product creation date - `Sku` - Sort by product SKU - `Published` - Sort by product published state - `Id` - Sort by product ID - `ProductType` - Sort by product type (e.g., Stock) - `VariantName` - Sort by product variant name - `Group` - Sort by product group - `StockQuantity` - Sort by available stock quantity

Type: `string` enum: `Position`, `Name`, `Price`, `CreatedOn`, `Sku`, `Published`, `Id`, `ProductType`, `VariantName`, `Group`, `StockQuantity`

### InfigoProductSpecificationAttributeInfo

Specification attribute information for a product. Specification attributes describe fixed product characteristics (e.g., weight, dimensions, material) displayed as a data table.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Id` | `integer` |  |  | The unique identifier of this specification attribute mapping. |
| `AttributeName` | `string` |  | yes | The name of the specification attribute (e.g., 'Weight', 'Material', 'Color'). |
| `AttributeOption` | `string` |  | yes | The value/option for this specification (e.g., '500g', 'Cotton', 'Blue'). |

### InfigoProductSpecificationAttributeInfoV2

Represents specification attribute information for a product in API version 2

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Id` | `integer` |  | yes | The unique identifier of the specification attribute mapping |
| `AttributeName` | `string` |  | yes | The name of the specification attribute |
| `AttributeOption` | `string` |  | yes | The value/option of the specification attribute |
| `ShowOnProductPage` | `boolean` |  |  | Indicates whether this specification attribute should be displayed on the product page |
| `HideFromCustomer` | `boolean` |  |  | Indicates whether this specification attribute should be hidden from customers |
| `DisplayOrder` | `integer` |  |  | The display order for this specification attribute |
| `MisConfigurations` | [`InfigoApiMisConfig`](infigo-api-schemas.md#infigoapimisconfig)[] |  | yes | This will include the reference/link between this entity and an external system, with management handled by a MIS Plugin. |

### InfigoProductTemplateSyncInfo

Product template synchronization information model. Contains metadata about a product template's sync state, including identifiers, timestamps, and hash verification.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `CategoryId` | `integer` |  |  | The unique identifier of the product category. |
| `CategoryName` | `string` |  | yes | The name of the product category. |
| `ProductId` | `integer` |  |  | Infigo product id |
| `ProductName` | `string` |  | yes | The name of the product. |
| `ProductType` | `string` |  | yes | The letter identifier for the product type. |
| `Timestamp` | `string(date-time)` |  |  | The timestamp when the product template was last synchronized, in UTC. |
| `Sha256Hash` | `string` |  | yes | SHA-256 hash of the product template content for integrity verification. Used to detect changes and ensure data consistency. |
| `MessageSentUtc` | `string(date-time)` |  |  | The UTC timestamp when this synchronization message was sent. |

### InfigoProductType

The product creation strategy that determines which product factory builds and manages the product. Possible values: - `0` - Nop - `1` - Infigo - `2` - MultiPart - `3` - Dynamic - `5` - Custom - `6` - Symphony - `7` - PdfStatic

Type: `integer` enum: `0`, `1`, `2`, `3`, `5`, `6`, `7`

### InfigoQuoteAttributeMetaData

Represents metadata for a specific attribute within a quote

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Name` | `string` |  | yes | Attribute System name |
| `Locked` | `boolean` |  |  | This field indicates whether an attribute with the name `(Name)` is locked and cannot be changed. |

### InfigoQuoteIdsApiResponse

Response returned by List quote IDs by customer: the standard API response wrapper plus the customer's quote ids. Extra fields are omitted from XML responses.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `CatfishQuoteIds` | `object` |  | yes | The ids of the customer's quotes: a JSON array of integers, or a JSON-encoded array string on servers with Api:WriteExtraResponseFieldsAsJson off. |
| `Success` | `boolean` |  |  | Indicates whether the operation completed successfully. When false, check ContextInfo.ErrorList for error details. |
| `Code` | `string` |  | yes | A response code identifying the result type (e.g., 'OK', 'CREATED', 'ERROR'). |
| `ContextInfo` | [`InfigoContextInfo`](infigo-api-schemas.md#infigocontextinfo) |  | yes | Context information containing any errors, warnings, or messages from the operation. |
| `HelpUrl` | `string` |  | yes | URL to documentation or help resources for troubleshooting issues with this endpoint. |
| `Message` | `string` |  | yes | A human-readable message describing the result of the operation. |

### InfigoQuoteMarkupType

Pricing adjustment method applied to quote calculations. Possible values: - `0` - None - No markup applied; base price is used directly. - `1` - Percentage - Markup calculated as a percentage of the base price. - `2` - Absolute - Markup is a fixed monetary amount added to the base price. - `3` - Fixed - Override price; replaces calculated price with a fixed value.

Type: `integer` enum: `0`, `1`, `2`, `3`

### InfigoQuoteMetaData

Additional metadata for quote configuration.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Attributes` | [`InfigoQuoteAttributeMetaData`](infigo-api-schemas.md#infigoquoteattributemetadata)[] |  | yes | The collection of attribute metadata for this quote |
| `LockQuantity` | `boolean` |  |  | If this option is set to `true`, the quantity selector will be disabled. |
| `LockMarkup` | `boolean` |  |  | If this option is set to `true`, the markup selector will be disabled. |

### InfigoQuoteStatus

Lifecycle status of a saved quote determining its availability for use. Possible values: - `0` - Active - Quote is active and available for ordering. - `10` - Inactive - Quote is temporarily inactive and cannot be used. - `20` - Completed - Quote has been fulfilled; all allowed uses have been consumed. - `30` - Expired - Quote has passed its validity period and is no longer usable. - `40` - Archived - Quote has been archived for historical reference but cannot be used. - `60` - Deleted - Quote has been deleted from the system.

Type: `integer` enum: `0`, `10`, `20`, `30`, `40`, `60`

### InfigoQuoteUsageType

Determines how many times a quote can be used for ordering Possible values: - `0` - Infinite - Quote can be used unlimited times with no restrictions. - `1` - OneTime - Quote can only be used once, then becomes unavailable. - `2` - NTimes - Quote can be used a specific number of times as configured. - `3` - Request - Quote is a request that requires approval before use.

Type: `integer` enum: `0`, `1`, `2`, `3`

### InfigoRecordOrderApiResponse

Response returned by Record order: the standard API response wrapper plus the id of the placed order. Extra fields are omitted from XML responses.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `CatfishOrderId` | `integer` |  | yes | The Catfish id of the order that was placed. |
| `ActionId` | `string(uuid)` |  | yes | The id to poll the action status endpoint with. Returned only with ProcessingMode ValidateAndCreate, when the order has not been created yet. |
| `Success` | `boolean` |  |  | Indicates whether the operation completed successfully. When false, check ContextInfo.ErrorList for error details. |
| `Code` | `string` |  | yes | A response code identifying the result type (e.g., 'OK', 'CREATED', 'ERROR'). |
| `ContextInfo` | [`InfigoContextInfo`](infigo-api-schemas.md#infigocontextinfo) |  | yes | Context information containing any errors, warnings, or messages from the operation. |
| `HelpUrl` | `string` |  | yes | URL to documentation or help resources for troubleshooting issues with this endpoint. |
| `Message` | `string` |  | yes | A human-readable message describing the result of the operation. |

### InfigoRecordOrderProcessingMode

How Record order processes the request. Default CreateNow. Possible values: - `0` - CreateNow - Validates the request and creates the order before responding; returns its CatfishOrderId. - `1` - ValidateAndCreate - Answers request errors at once (400, no ActionId); otherwise returns an ActionId, checks the files asynchronously, reports all errors together and creates the order only if every check passes.

Type: `integer` enum: `0`, `1`

### InfigoRecurringProductCyclePeriod

Represents the unit of time between cycles of a recurring product. Possible values: - `0` - Days - The recurring cycle is measured in days. - `10` - Weeks - The recurring cycle is measured in weeks. - `20` - Months - The recurring cycle is measured in months. - `30` - Years - The recurring cycle is measured in years.

Type: `integer` enum: `0`, `10`, `20`, `30`

### InfigoSearchBySkuResponseModel

Response model for SKU search results. Contains either a product or a product attribute combination depending on whether the SKU matched a main product or a variant.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Type` | [`InfigoSkuEntityType`](infigo-api-schemas.md#infigoskuentitytype) |  |  | Indicates whether this result is a Product or ProductAttributeCombination. Determines which property (Product or ProductAttributeCombination) contains the data. Possible values: - `0` - Product - SKU belongs to the main product. - `1` - ProductAttributeCombination - SKU belongs to a product attribute combination (variant). |
| `Product` | [`InfigoProductInfo`](infigo-api-schemas.md#infigoproductinfo) |  | yes | The product information when Type is Product. Contains full product details including pricing, stock, and attributes. |
| `ProductAttributeCombination` | [`InfigoProductAttributeCombination`](infigo-api-schemas.md#infigoproductattributecombination) |  | yes | The attribute combination when Type is ProductAttributeCombination. Contains variant-specific SKU, stock, and pricing for a specific attribute combination. |

### InfigoSetJobModel

Request model for updating the status of a download job. Used to track the processing state of files in the download system.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `DownloadId` | `string(uuid)` | yes |  | The unique identifier (GUID) of the download job to update. This ID is returned when creating or querying jobs. |
| `Status` | [`InfigoJobStatusEnum`](infigo-api-schemas.md#infigojobstatusenum) | yes |  | The new status to set for the job. See JobStatusEnum for valid values including Pending, Processing, Completed, Failed states. Possible values: - `0` - Created - Job has been created but download has not started - `1` - Downloading - Job is currently downloading the file - `2` - Downloaded - Job has successfully completed the download - `3` - Failed - Job failed to complete the download |

### InfigoShareTiersEnum

Controls how quantity-tier pricing is shared across products and attributes in the cart. Possible values: - `0` - NoShare - `1` - SameProducts - `2` - SameProductsAndAttributes - `3` - SameProductsAndSelectedAttributes

Type: `integer` enum: `0`, `1`, `2`, `3`

### InfigoShippingStateValues

Shipping fulfillment status for the order. Possible values: - `10` - ShippingNotRequired - Order contains only digital products; no shipping required. - `20` - NotYetShipped - Order awaiting shipment. - `30` - Shipped - Order has been dispatched to carrier. - `40` - Delivered - Order delivered to recipient.

Type: `integer` enum: `10`, `20`, `30`, `40`

### InfigoSkuEntityType

Entity type indicating whether a SKU belongs to a product or variant. Possible values: - `0` - Product - SKU belongs to the main product. - `1` - ProductAttributeCombination - SKU belongs to a product attribute combination (variant).

Type: `integer` enum: `0`, `1`

### InfigoSortDirection

Specifies the direction for sorting results Possible values: - `0` - Asc - Sort in ascending order (A to Z, 0 to 9) - `1` - Desc - Sort in descending order (Z to A, 9 to 0)

Type: `integer` enum: `0`, `1`

### InfigoSpecificationAttributeRequest

Represents a request to create or update a product specification attribute

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Id` | `integer` |  | yes | The unique identifier of the specification attribute mapping (optional for create, required for update) |
| `AttributeName` | `string` |  | yes | The name of the specification attribute |
| `AttributeOption` | `string` |  | yes | The value/option of the specification attribute |
| `ShowOnProductPage` | `boolean` |  |  | Indicates whether this specification attribute should be displayed on the product page |
| `HideFromCustomer` | `boolean` |  |  | Indicates whether this specification attribute should be hidden from customers |
| `DisplayOrder` | `integer` |  |  | The display order for this specification attribute |
| `MisConfigurations` | [`InfigoApiMisConfig`](infigo-api-schemas.md#infigoapimisconfig)[] |  | yes | This will include the reference/link between this entity and an external system, with management handled by a MIS Plugin. |

### InfigoStatus

Enumeration of storefront operational states defining the lifecycle and availability of a storefront. Possible values: - `1` - Active - Storefront is fully operational and accepting traffic. - `2` - Inactive - Storefront is temporarily inactive but not deleted. - `3` - Disabled - Storefront has been administratively disabled. - `4` - Deleted - Storefront has been soft-deleted and is no longer accessible. - `5` - Test - Storefront is in test mode, typically for staging/QA purposes. - `6` - InitializationPending - Storefront creation is pending initialization. - `7` - Initializing - Storefront is currently being initialized with default data. - `8` - InitializationFailed - Storefront initialization failed and requires attention.

Type: `integer` enum: `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`

### InfigoStatusTypeEnum

Tracks the processing stages of order products through external system interactions. Possible values: - `25` - OutputDownloaded - Output file has been downloaded by an external system. - `26` - OutputVerified - Output file has been verified as correct by an external system. - `68` - JobTicketDownloaded - Job ticket has been downloaded by an external system. - `69` - JobTicketVerified - Job ticket has been verified as correct by an external system.

Type: `integer` enum: `25`, `26`, `68`, `69`

### InfigoStorageFolder

Represents a storage folder configuration for file storage. Storage folders define locations where various types of files (outputs, job tickets, uploads, etc.) are stored.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Id` | `integer` |  |  | The unique identifier of the storage folder. |
| `Type` | `integer` |  |  | The type of storage folder indicating what content it holds (e.g., outputs, job tickets, uploads, templates). Values are defined by StorageFolderType enum. |
| `UNCPath` | `string` |  | yes | The Universal Naming Convention (UNC) path to the storage location. Example: '\\server\share\folder' for network paths or local paths like 'C:\Storage\Outputs'. |

### InfigoStorageFolderTypeString

Possible values: - `Media` - `PDFTemplate` - `JobProcessing` - `HotFolder` - `Any` - `StaticPDF` - `StorefrontSpecificStorage` - `UploadLocation` - `MegaEditCategory` - `MegaEditProduct` - `ExportLocation` - `Conflicts` - `MisTempData` - `AuditLogs` - `Temp` - `AdditionalData` - `Variables` - `Pictures` - `InkSaving` - `TroubleshootingRecording` - `TraceSnapshot`

Type: `string` enum: `Media`, `PDFTemplate`, `JobProcessing`, `HotFolder`, `Any`, `StaticPDF`, `StorefrontSpecificStorage`, `UploadLocation`, `MegaEditCategory`, `MegaEditProduct`, `ExportLocation`, `Conflicts`, `MisTempData`, `AuditLogs`, `Temp`, `AdditionalData`, `Variables`, `Pictures`, `InkSaving`, `TroubleshootingRecording`, `TraceSnapshot`

### InfigoStorefrontAliasModel

Storefront binding (alias or domain) with its SSL provisioning details.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Id` | `integer` |  |  | Unique identifier of the storefront binding. |
| `Url` | `string` |  | yes | Hostname or URL of the binding. |
| `SslModeId` | [`InfigoAccountAliasSslMode`](infigo-api-schemas.md#infigoaccountaliassslmode) |  |  | Numeric SSL provisioning mode of the binding (see AccountAliasSslMode). Possible values: - `0` - Unknown - SSL provisioning mode not specified. - `1` - ByInfigo - Infigo auto-provisions and renews the SSL certificate. - `2` - ByCustomer - Customer manages the SSL certificate. |
| `SslMode` | `string` |  | yes | Human-readable SSL provisioning mode name. |
| `BindingTypeId` | [`InfigoAccountAliasType`](infigo-api-schemas.md#infigoaccountaliastype) |  |  | Numeric binding type of the binding (see AccountAliasType). Possible values: - `0` - Alias - Alias binding (alternate hostname for the storefront). - `1` - Domain - Domain binding (fully-qualified domain mapped to the storefront). |
| `BindingType` | `string` |  | yes | Human-readable binding type name. |

### InfigoStorefrontSetupModel

Response model containing storefront document generation settings. Defines the file naming patterns used when generating order-related documents.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `PackagingSlipFileNamePattern` | `string` |  | yes | The file name pattern template for packaging slip PDF generation. Supports placeholders like {OrderId}, {OrderDate}, {CustomerName} for dynamic naming. Example: 'PackingSlip_{OrderId}_{OrderDate:yyyyMMdd}.pdf' |
| `InvoiceFileNamePattern` | `string` |  | yes | The file name pattern template for invoice PDF generation. Supports placeholders for dynamic naming based on order and customer data. Example: 'Invoice_{OrderId}_{CustomerName}.pdf' |
| `JobTicketFileNamePattern` | `string` |  | yes | The file name pattern template for job ticket PDF generation. Job tickets contain production instructions for fulfillment. Example: 'JobTicket_{OrderLineItemId}_{ProductName}.pdf' |

### InfigoTouchJobResponseModel

Response model for the TouchJob operation indicating whether the job session was successfully refreshed/extended. Used to keep editor sessions alive.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `IsSuccess` | `boolean` |  |  | Indicates whether the touch operation was successful. True if the job session was refreshed, false if errors occurred. |
| `Errors` | `string`[] |  | yes | List of error messages if the operation failed. Empty when IsSuccess is true. |

### InfigoUpdateMisExternalRefRequest

Request model for updating the external reference ID linking an Infigo entity to an external MIS system. Used to establish bidirectional sync between systems.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Id` | `string` | yes | yes | The Infigo entity identifier (e.g., order ID, customer ID, product variant ID). The format depends on the EntityType being updated. |
| `ExternalId` | `string` |  | yes | The external identifier in the MIS system to link to this Infigo entity. Set to null or empty to remove an existing external reference. |
| `MisPluginSystemName` | `string` | yes | yes | The system name of the MIS plugin managing this external reference (e.g., 'MIS.PrintIQ', 'MIS.Symphony', 'MIS.Custom'). Must match an installed MIS plugin. |
| `EntityType` | [`InfigoMisEntityTypeModel`](infigo-api-schemas.md#infigomisentitytypemodel) | yes |  | The type of entity being linked. Determines which Infigo entity table the external reference will be associated with. Possible values: - `0` - ProductVariant - Product variant (SKU-level product entity). - `1` - Order - Order record. - `2` - Address - Customer or company address. - `3` - Customer - Customer account. - `4` - Department - Department within a B2B organization. - `5` - SymphonyItemPrint - Symphony print item. - `6` - SymphonyItemGroup - Symphony item group. - `7` - ProductVariantAttribute - Product variant attribute definition. - `8` - ProductVariantAttributeValue - Product variant attribute value. - `9` - ProductGroupAttribute - Product group attribute definition. - `10` - ProductGroupAttributeValue - Product group attribute value. - `11` - CheckoutAttribute - Checkout attribute. - `12` - ProductSpecificationAttribute - Product specification attribute. - `13` - DeliveryMethod - Delivery/shipping method. - `14` - MisApi - MIS API configuration. - `15` - ProductVariantAttributeCombination - Product variant attribute combination (variant). - `16` - ProductGroupAttributeCombination - Product group attribute combination. - `17` - ProductGroup - Product group. - `18` - OrderLine - Order line item (job). - `19` - CheckoutAttributeValue - Checkout attribute value. - `20` - Language - Language configuration. - `21` - Country - Country configuration. - `22` - SavedQuote - Saved quote. - `23` - HotFolder - Hot folder configuration. - `24` - UploadLocation - Upload location configuration. - `25` - Category - Product category. - `26` - MessageTemplate - Email/message template. - `27` - Supplier - Supplier record. - `28` - EditableContent - Editable content block. - `29` - TaxCategory - Tax category. - `30` - CustomerRole - Customer role/group. - `31` - Storefront - `32` - RequestContextGroup - Request context group. - `33` - ShoppingCartItem - Shopping cart item. - `34` - ApiAuthToken - API authentication token. - `35` - JobId - Job identifier. - `36` - Discount - Discount / promo code. |

### InfigoUpdateNotesRequest

Request model for updating the notes/comments associated with an order line item. Notes can contain production instructions, customer requests, or internal comments.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `JobId` | `string` | yes | yes | The unique identifier (Job ID) of the order line item to update. This is the same ID used in other OrderlineItem API operations. |
| `Notes` | `string` | yes | yes | The new notes content to set for the order line item. This will replace any existing notes. Pass an empty string to clear notes. |

### InfigoUpdateProductGroupRequest

Request model for updating an existing product group. Inherits all configuration properties from BaseProductGroupRequest and requires the Id of the group to update.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Id` | `integer` |  |  | The unique identifier of the product group to update. Must match an existing product group in the system. |
| `AdminComment` | `string` |  | yes | Internal administrative notes for this product group. Not visible to customers. |
| `Name` | `string` |  | yes | The name for the group. |
| `AvailableStartDateTimeUtc` | `string(date-time)` |  | yes | Indicated the start of the products availability. Provide value in UTC, as it will be converted in storefront timezone |
| `AvailableEndDateTimeUtc` | `string(date-time)` |  | yes | Indicated the end of the products availability. Provide value in UTC, as it will be converted in storefront timezone |
| `DefaultBasketQuantity` | `integer` |  | yes | The default quantity pre-filled in the basket when adding products from this group. |
| `MinimumBasketQuantity` | `integer` |  | yes | The minimum order quantity allowed for products in this group. |
| `MaximumBasketQuantity` | `integer` |  | yes | The maximum order quantity allowed for products in this group. |
| `OrderPackQuantity` | `integer` |  | yes | Indicates the quantity for packing depending on QuantitySelectorMode. |
| `QuantitySelectorMode` | [`InfigoApiQuantitySelectorMode`](infigo-api-schemas.md#infigoapiquantityselectormode) |  |  | Indicates the unit for packing. Possible values: - `0` - Units - Select quantity as individual units (1, 2, 3, etc.). - `1` - Packs - Select quantity as packs; each pack contains OrderPackQuantity units. |
| `Price` | `number(decimal)` |  | yes | The price products in a group will inherit. |
| `OrderProcessingFee` | `number(decimal)` |  | yes | Order fee products in the group will inherit, charged once per order. When several products define one, only the highest is applied. Interpreted according to OrderProcessingFeeType. Leave null to keep the current value (0 on create). |
| `OrderProcessingFeeType` | [`InfigoApiOrderProcessingFeeType`](infigo-api-schemas.md#infigoapiorderprocessingfeetype) |  |  | How OrderProcessingFee is calculated: a fixed amount, a percentage of the order subtotal, or a percentage of the order total. Leave null to keep the current value (Absolute on create). Possible values: - `0` - Absolute - Fixed amount in the store currency. - `1` - Percent - Percentage of the order subtotal. - `2` - PercentOfOrderTotal - Percentage of the order total, excluding the order fee itself. |
| `OrderLineHandlingFee` | `number(decimal)` |  | yes | Job fee products in the group will inherit, charged once for each order line. Leave null to keep the current value (0 on create). |
| `ProductHandlingFee` | `number(decimal)` |  | yes | Product fee products in the group will inherit, charged once per order for each distinct product. Leave null to keep the current value (0 on create). |
| `HasQuantityBasedPricing` | `boolean` |  | yes | Indicated whether the products in the group will have quantity based pricing. |
| `ShowOrderlineTotal` | `boolean` |  |  | Indicated whether the products in the group will have show tier prices per orderline. |
| `TierPrices` | [`InfigoApiTierPrice`](infigo-api-schemas.md#infigoapitierprice)[] |  | yes | A list of tier prices to provide when HasQuantityBasedPricing is enabled. |
| `ProductAttributes` | [`InfigoProductGroupAttributeRequest`](infigo-api-schemas.md#infigoproductgroupattributerequest)[] |  | yes | A list of group attributes to assign to group. An empty list will delete the assigned attributes values. |
| `AttributeCombinations` | [`InfigoProductAttributeCombinationRequest`](infigo-api-schemas.md#infigoproductattributecombinationrequest)[] |  | yes | A list of group attributes combinations out of assigned attributes to the group. An empty list will delete the assigned attributes values. |
| `MisConfigurations` | [`InfigoApiMisConfig`](infigo-api-schemas.md#infigoapimisconfig)[] |  | yes | This will include the reference/link between this entity and an external system, with management handled by a MIS Plugin. |

### InfigoUpdateProductInfoV2

Represents the response information after updating a product in API version 2

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Id` | `integer` |  |  | The unique identifier of the updated product |

### InfigoUpdateProductRequest

Request model for updating an existing product in the catalog. Extends BaseUpdateProductRequest with product attribute configuration.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Name` | `string` | yes | yes | The display name of the product shown in the storefront, search results, and order confirmations. Should be clear and descriptive. Maximum recommended length is 200 characters for optimal display across all themes. |
| `ProductAttributes` | [`InfigoProductAttributeRequest`](infigo-api-schemas.md#infigoproductattributerequest)[] |  | yes | List of product attributes to update for this product. When provided, this completely replaces the existing attribute configuration. To preserve existing attributes, omit this property or pass null. To remove all attributes, pass an empty list. Each attribute in the list should include its full configuration including all values and price adjustments. |
| `ProductId` | `integer` | yes |  | The unique identifier of the product to update. This is required to identify which product to modify. Use the ProductList or SearchProducts endpoints to find product IDs. |
| `Price` | `number(decimal)` |  | yes | Updated base price of the product in the store's default currency. Only provide this if you want to change the price. Omitting this field or setting to null will preserve the current price. Price changes take effect immediately for new orders. |
| `IsShippingEnabled` | `boolean` |  | yes | Updated shipping requirement flag. Set to true to enable shipping calculations for this product, false to disable. Useful when converting between physical and digital product types. |
| `Description` | `string` |  | yes | Short description of the product, typically displayed in product listings and search results. Keep concise (1-2 sentences) to encourage click-through to the full product page. Supports HTML formatting. |
| `FullDescription` | `string` |  | yes | Detailed product description displayed on the product detail page. Use this for comprehensive product information, specifications, features, and benefits. Supports full HTML formatting including images, tables, and embedded media. |
| `Tags` | `string`[] |  | yes | Array of tag names to associate with the product. Tags enable customers to find products through tag-based navigation and improve search discoverability. Tags that don't exist will be created automatically. Example: ['eco-friendly', 'premium', 'bestseller']. |
| `CategoryIds` | `integer`[] |  | yes | Array of category IDs to assign the product to. A product can belong to multiple categories for cross-listing. At least one category is recommended for the product to appear in storefront navigation. Use the CategoryList endpoint to find available category IDs. |
| `ProductGroupId` | `integer` |  | yes | Links the product to a product group for grouped product management. Product groups allow coordinated pricing, inventory, and promotional rules across related products. Leave null if the product is not part of a group. |
| `SKU` | `string` |  | yes | Stock Keeping Unit - a unique identifier for inventory tracking and external system integration. Must be unique across all products if provided. Used by the SearchProductsBySKU and UpdateStockBySku endpoints. Typically follows your organization's SKU naming convention (e.g., 'BC-GLOSS-500'). |

### InfigoUpdateProductRequestV2

Base request model for product updates containing common properties for modifying existing products.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Name` | `string` |  | yes | Updated display name of the product shown in the storefront, search results, and order confirmations. Omitting this field or sending null, an empty or a whitespace-only value preserves the current name. |
| `AdminComment` | `string` |  | yes | Internal administrative notes about this product. Visible only to administrators and not shown to customers. Use for tracking product status, special handling instructions, or internal documentation. |
| `Published` | `boolean` |  | yes | Indicates whether the product is published and visible to customers. When true, the product appears in the catalog and can be purchased. When false, the product is hidden from customers but remains accessible to administrators. When null, preserves the current publication status. |
| `AvailableStartDateTimeUtc` | `string(date-time)` |  | yes | Start date and time (in UTC) when the product becomes available for purchase. Before this date, the product will not be visible or purchasable by customers. Use for scheduled product launches or time-limited availability. Leave null to preserve current setting. |
| `AvailableEndDateTimeUtc` | `string(date-time)` |  | yes | End date and time (in UTC) when the product is no longer available for purchase. After this date, the product becomes unavailable to customers. Use for seasonal products, limited-time offers, or products being phased out. Leave null to preserve current setting. |
| `SkipProductDetails` | `boolean` |  |  | When true, skips generating or displaying detailed product information pages. Useful for simple products that don't require extensive descriptions or when product details are managed externally. The product may still be orderable through other interfaces like quick order forms. |
| `HasQuantityBasedPricing` | `boolean` |  |  | Indicates whether this product uses quantity-based pricing (volume discounts). When true, different price tiers apply based on order quantity, specified in the TierPrices collection. Enables bulk discount structures where unit price decreases as quantity increases. |
| `ShowOrderlineTotal` | `boolean` |  |  | Controls whether the order line total is displayed to customers during checkout and on order confirmation. When true, shows the extended price (unit price × quantity) for each line item. When false, only shows unit pricing, useful for certain pricing models or customer agreements. |
| `UseMultiTierSpread` | `boolean` |  | yes | When true, spreads quantity-based pricing across multiple tiers rather than applying a single tier price to the whole quantity, so different portions of the ordered quantity are priced at their respective tier rates. Leave null to preserve the current setting. |
| `UseInterpolationForTierPricing` | `boolean` |  | yes | When true, interpolates prices between defined tier thresholds instead of using discrete tier steps, producing a smoothed unit price for quantities that fall between tiers. Leave null to preserve the current setting. |
| `ShareTiersOnCart` | [`InfigoShareTiersEnum`](infigo-api-schemas.md#infigosharetiersenum) |  |  | Controls how quantity tier pricing is shared across matching line items in the cart, for example whether quantities of the same product are combined to qualify for higher discount tiers. Leave null to preserve the current setting. Possible values: - `0` - NoShare - `1` - SameProducts - `2` - SameProductsAndAttributes - `3` - SameProductsAndSelectedAttributes |
| `MinimumBasketQuantity` | `integer` |  | yes | Minimum quantity that must be ordered. Prevents orders below this threshold - useful for products with minimum production runs or bulk-only items. When set, customers cannot add fewer items to their basket. Leave null to preserve current setting or remove restriction. |
| `DefaultBasketQuantity` | `integer` |  | yes | Default quantity pre-filled in the quantity selector when customers view the product. Use to suggest common order quantities and streamline the purchasing process. Should be between MinimumBasketQuantity and MaximumBasketQuantity if those are set. Leave null to preserve current setting. |
| `MaximumBasketQuantity` | `integer` |  | yes | Maximum quantity that can be ordered in a single order. Useful for limiting orders due to production capacity, promotional restrictions, or inventory constraints. Leave null to preserve current setting or remove restriction. |
| `OrderPackQuantity` | `integer` |  | yes | Quantity increment for ordering (pack size). When set, customers can only order in multiples of this value (e.g., if set to 50, customers can order 50, 100, 150, etc.). Useful for products sold in packs or bundles. Leave null to preserve current setting. |
| `QuantitySelectorMode` | [`InfigoApiQuantitySelectorMode`](infigo-api-schemas.md#infigoapiquantityselectormode) |  |  | Controls how customers select quantity on the product page. Options include dropdown, text input, or predefined quantity buttons. The optimal mode depends on your product's typical order quantities and customer ordering patterns. Leave null to preserve current setting. Possible values: - `0` - Units - Select quantity as individual units (1, 2, 3, etc.). - `1` - Packs - Select quantity as packs; each pack contains OrderPackQuantity units. |
| `MisConfigurations` | [`InfigoApiMisConfig`](infigo-api-schemas.md#infigoapimisconfig)[] |  | yes | Management Information System (MIS) configurations that integrate this product with external production or fulfillment systems. Each configuration defines how the product maps to external systems for order processing, inventory management, or production workflows. Provide this collection to update MIS integration settings. |
| `SpecificationAttributes` | [`InfigoSpecificationAttributeRequest`](infigo-api-schemas.md#infigospecificationattributerequest)[] |  | yes | Product specifications and technical attributes displayed on the product detail page. These are informational attributes (e.g., dimensions, material, color) that describe the product but don't affect pricing or inventory. Different from ProductAttributes which are customer-selectable options. Provide this collection to replace existing specifications. |
| `TierPrices` | [`InfigoApiTierPrice`](infigo-api-schemas.md#infigoapitierprice)[] |  | yes | Volume-based pricing tiers that offer discounts for larger quantity purchases. Each tier defines a quantity threshold and corresponding price. When HasQuantityBasedPricing is true, the system applies the appropriate tier price based on order quantity. Provide this collection to replace existing tier pricing. |
| `ProductAttributes` | [`InfigoProductAttributeRequestV2`](infigo-api-schemas.md#infigoproductattributerequestv2)[] |  | yes | Customer-selectable product attributes that define product variations and options (e.g., size, color, finish, custom text). Each attribute can have multiple values, may affect pricing, and can be required or optional. Provide this collection to replace existing product attributes. |
| `AttributeCombinations` | [`InfigoProductAttributeCombinationRequest`](infigo-api-schemas.md#infigoproductattributecombinationrequest)[] |  | yes | Specific combinations of product attributes that define distinct product variants with their own SKU, price, and inventory. Each combination represents a unique variant (e.g., 'Red-Large', 'Blue-Small') with its own stock keeping and pricing rules. Provide this collection to replace existing attribute combinations. |
| `PricingScript` | [`InfigoPricingScriptRequest`](infigo-api-schemas.md#infigopricingscriptrequest) |  | yes | Optional pricing script to attach to or update on the product. |
| `ManageInventoryMethod` | [`InfigoManageInventoryMethod`](infigo-api-schemas.md#infigomanageinventorymethod) |  |  | Determines how inventory is tracked for this product, such as not tracked, tracked by product, or tracked by attribute combination. Leave null to preserve the current setting. Possible values: - `0` - DontManageStock - `1` - ManageStock - `2` - ManageStockByAttributes |
| `StockValue` | `integer` |  | yes | Current stock quantity available for this product when inventory is tracked at the product level. Leave null to preserve the current setting. |
| `DisplayStockAvailability` | `boolean` |  | yes | When true, displays stock availability status (such as in stock or out of stock) to customers on the product page. Leave null to preserve the current setting. |
| `DisplayStockQuantity` | `boolean` |  | yes | When true, shows the exact remaining stock quantity to customers in addition to availability status. Leave null to preserve the current setting. |
| `MinStockQuantity` | `integer` |  | yes | Stock level at which the configured low-stock activity is triggered. When stock reaches this value the product is treated as low in stock. Leave null to preserve the current setting. |
| `LowStockActivity` | [`InfigoLowStockActivity`](infigo-api-schemas.md#infigolowstockactivity) |  |  | Action taken automatically when stock reaches the minimum stock quantity, such as doing nothing, disabling the buy button, or unpublishing the product. Leave null to preserve the current setting. Possible values: - `0` - Nothing - Take no action when stock runs low. - `1` - EnableOrDisableBuyButton - Enable or disable the buy button based on stock availability. - `2` - PublishOrUnpublish - Publish or unpublish the product based on stock availability. - `3` - OnlyDisableBuyButton - Disable the buy button when stock runs low. - `4` - OnlyUnpublish - Unpublish the product when stock runs low. |
| `NotifyAdminForQuantityBelow` | `integer` |  | yes | Stock threshold below which an administrator notification is sent, enabling timely restocking. Leave null to preserve the current setting. |
| `BackorderMode` | [`InfigoBackorderMode`](infigo-api-schemas.md#infigobackordermode) |  |  | Controls how out-of-stock orders are handled, such as disallowing backorders, allowing them, or allowing them while notifying the customer. Leave null to preserve the current setting. Possible values: - `0` - NoBackorders - `1` - AllowQtyBelow0 - `2` - AllowQtyBelow0AndNotifyCustomer |
| `AllowBackInStockSubscriptions` | `boolean` |  | yes | When true, allows customers to subscribe for a notification when an out-of-stock product becomes available again. Leave null to preserve the current setting. |
| `OldPrice` | `number(decimal)` |  | yes | Previous or reference price used to show a discount or strikethrough comparison against the current price. Leave null to preserve the current setting. |
| `ProductCost` | `number(decimal)` |  | yes | Internal cost of the product used for margin and profit calculations. Not shown to customers. Leave null to preserve the current setting. |
| `OrderProcessingFee` | `number(decimal)` |  | yes | Order fee charged once per order when this product is in the cart. When several products define one, only the highest is applied. Interpreted according to OrderProcessingFeeType. Leave null to preserve the current setting. |
| `OrderProcessingFeeType` | [`InfigoApiOrderProcessingFeeType`](infigo-api-schemas.md#infigoapiorderprocessingfeetype) |  |  | How OrderProcessingFee is calculated: a fixed amount, a percentage of the order subtotal, or a percentage of the order total. Leave null to preserve the current setting. Possible values: - `0` - Absolute - Fixed amount in the store currency. - `1` - Percent - Percentage of the order subtotal. - `2` - PercentOfOrderTotal - Percentage of the order total, excluding the order fee itself. |
| `OrderLineHandlingFee` | `number(decimal)` |  | yes | Job fee charged once for each order line of this product. Leave null to preserve the current setting. |
| `ProductHandlingFee` | `number(decimal)` |  | yes | Product fee charged once per order for this product, however many lines it occupies. Leave null to preserve the current setting. |
| `SpecialPrice` | `number(decimal)` |  | yes | Temporary promotional price applied while the special price date range is active. Leave null to preserve the current setting. |
| `SpecialPriceStartDateTimeUtc` | `string(date-time)` |  | yes | Start date and time (in UTC) from which the special promotional price becomes effective. Leave null to preserve the current setting. |
| `SpecialPriceEndDateTimeUtc` | `string(date-time)` |  | yes | End date and time (in UTC) after which the special promotional price no longer applies. Leave null to preserve the current setting. |
| `CallForPrice` | `boolean` |  | yes | When true, hides the price and prompts customers to contact the store for pricing instead of purchasing directly. Leave null to preserve the current setting. |
| `CustomerEntersPrice` | `boolean` |  | yes | When true, allows the customer to enter their own price for the product, for example for donations or pay-what-you-want items. Leave null to preserve the current setting. |
| `MinimumCustomerEnteredPrice` | `number(decimal)` |  | yes | Minimum price a customer is allowed to enter when customer-entered pricing is enabled. Leave null to preserve the current setting. |
| `MaximumCustomerEnteredPrice` | `number(decimal)` |  | yes | Maximum price a customer is allowed to enter when customer-entered pricing is enabled. Leave null to preserve the current setting. |
| `DisableBuyButton` | `boolean` |  | yes | When true, hides the add-to-cart/buy button so the product cannot be purchased directly while remaining visible in the catalog. Leave null to preserve the current setting. |
| `DisableWishlistButton` | `boolean` |  | yes | When true, hides the add-to-wishlist button for this product. Leave null to preserve the current setting. |
| `RequiresQuote` | `boolean` |  | yes | When true, the product must be quoted before purchase, routing customers through a quote request rather than direct checkout. Leave null to preserve the current setting. |
| `IsFreeShipping` | `boolean` |  | yes | When true, this product ships free of charge and is excluded from shipping cost calculations. Leave null to preserve the current setting. |
| `AdditionalShippingCharge` | `number(decimal)` |  | yes | Extra shipping charge added specifically for this product on top of standard shipping rates. Leave null to preserve the current setting. |
| `AdditionalShippingChargeType` | [`InfigoAdditionalShippingChargeType`](infigo-api-schemas.md#infigoadditionalshippingchargetype) |  |  | Determines how the additional shipping charge is applied, such as a flat amount per order or multiplied by item quantity. Leave null to preserve the current setting. Possible values: - `0` - PerUnit - Apply the additional shipping charge per unit (multiplied by quantity). - `1` - PerOrderLine - Apply the additional shipping charge once per order line regardless of quantity. |
| `Weight` | `number(decimal)` |  | yes | Physical weight of the product used for shipping cost calculations. Leave null to preserve the current setting. |
| `Length` | `number(decimal)` |  | yes | Physical length dimension of the product used for shipping and packaging calculations. Leave null to preserve the current setting. |
| `Width` | `number(decimal)` |  | yes | Physical width dimension of the product used for shipping and packaging calculations. Leave null to preserve the current setting. |
| `Height` | `number(decimal)` |  | yes | Physical height dimension of the product used for shipping and packaging calculations. Leave null to preserve the current setting. |
| `IsTaxExempt` | `boolean` |  | yes | When true, the product is exempt from tax and no tax is calculated on its sale. Leave null to preserve the current setting. |
| `TaxCategoryIds` | `integer`[] |  | yes | Identifiers of the tax categories assigned to this product, determining which tax rates apply. Leave null to preserve the current setting. |
| `DisplayOrder` | `integer` |  | yes | Sort order used to position the product relative to others in listings, with lower values displayed first. Leave null to preserve the current setting. |
| `EnableDeliveryCountdown` | `boolean` |  | yes | When true, shows a delivery countdown timer indicating the cutoff time for same-day or next-day dispatch. Leave null to preserve the current setting. |
| `IsDownload` | `boolean` |  | yes | When true, marks the product as a downloadable digital item rather than a physical product. Leave null to preserve the current setting. |
| `UnlimitedDownloads` | `boolean` |  | yes | When true, allows the customer to download the digital product an unlimited number of times. Leave null to preserve the current setting. |
| `MaxNumberOfDownloads` | `integer` |  | yes | Maximum number of times the digital product can be downloaded when downloads are limited. Leave null to preserve the current setting. |
| `DownloadExpirationDays` | `integer` |  | yes | Number of days after purchase during which the digital product remains available for download before the link expires. Leave null to preserve the current setting. |
| `DownloadActivationType` | [`InfigoDownloadActivationType`](infigo-api-schemas.md#infigodownloadactivationtype) |  |  | Controls when a digital download becomes available, such as immediately after purchase or after manual approval. Leave null to preserve the current setting. Possible values: - `1` - WhenOrderIsPaid - Activate the download once the order has been paid. - `10` - Manually - Activate the download manually by an administrator. |
| `HasSampleDownload` | `boolean` |  | yes | When true, provides a downloadable sample or preview of the digital product before purchase. Leave null to preserve the current setting. |
| `HasUserAgreement` | `boolean` |  | yes | When true, requires the customer to accept a user agreement before purchasing or downloading the product. Leave null to preserve the current setting. |
| `UserAgreementText` | `string` |  | yes | Text of the user agreement that customers must accept when a user agreement is required for this product. |
| `IsRecurring` | `boolean` |  | yes | When true, marks the product as a recurring subscription that bills on a repeating schedule. Leave null to preserve the current setting. |
| `RecurringCycleLength` | `integer` |  | yes | Length of each recurring billing cycle, measured in the units defined by the recurring cycle period. Leave null to preserve the current setting. |
| `RecurringCyclePeriod` | [`InfigoRecurringProductCyclePeriod`](infigo-api-schemas.md#infigorecurringproductcycleperiod) |  |  | Time unit for the recurring billing cycle, such as days, weeks, months, or years. Leave null to preserve the current setting. Possible values: - `0` - Days - The recurring cycle is measured in days. - `10` - Weeks - The recurring cycle is measured in weeks. - `20` - Months - The recurring cycle is measured in months. - `30` - Years - The recurring cycle is measured in years. |
| `RecurringTotalCycles` | `integer` |  | yes | Total number of recurring billing cycles before the subscription ends. Leave null to preserve the current setting. |
| `IsGiftCard` | `boolean` |  | yes | When true, marks the product as a gift card that issues a redeemable balance upon purchase. Leave null to preserve the current setting. |
| `GiftCardType` | [`InfigoGiftCardType`](infigo-api-schemas.md#infigogiftcardtype) |  |  | Type of gift card, such as virtual (delivered by email) or physical (shipped to the customer). Leave null to preserve the current setting. Possible values: - `0` - Virtual - A virtual gift card delivered electronically. - `1` - Physical - A physical gift card shipped to the customer. |
| `IsPrepayProduct` | `boolean` |  | yes | When true, marks the product as a prepay item where the customer pays an amount in advance toward future purchases. Leave null to preserve the current setting. |
| `PrepayAmount` | `number(decimal)` |  | yes | Amount the customer prepays when purchasing this prepay product. Leave null to preserve the current setting. |
| `ShowOnHomePage` | `boolean` |  | yes | When true, features this product on the storefront home page. Leave null to preserve the current setting. |
| `HomePageProductOrder` | `integer` |  | yes | Sort order used to position this product among featured products on the home page, with lower values displayed first. Leave null to preserve the current setting. |
| `ShowProductInSearch` | `boolean` |  | yes | When true, includes this product in storefront search results. Leave null to preserve the current setting. |
| `AllowToUseProductWhereNotSearchable` | `boolean` |  | yes | When true, allows the product to be used or ordered through direct links even when it is excluded from search. Leave null to preserve the current setting. |
| `AllowCustomerReviews` | `boolean` |  | yes | When true, allows customers to leave reviews and ratings on this product. Leave null to preserve the current setting. |
| `RequestPriceOnLandingPage` | `boolean` |  | yes | When true, displays a request-a-price call to action on the product landing page instead of a fixed price. Leave null to preserve the current setting. |
| `RequiresApproval` | `boolean` |  | yes | When true, orders for this product require approval before they can be processed. Leave null to preserve the current setting. |
| `AdditionalDescription` | `string` |  | yes | Supplementary product description shown in addition to the main product description. |
| `AdditionalTabText` | `string` |  | yes | Content displayed in an additional tab on the product detail page, used for extra information such as care instructions or specifications. |
| `TeaserDetails` | `string` |  | yes | Short teaser or summary text used to preview the product in listings or promotional areas. |
| `SearchTerms` | `string` |  | yes | Custom keywords used to improve the discoverability of the product in search. Separate terms with commas or spaces. |
| `EmbedVideoCode` | `string` |  | yes | Embed code or markup for a product video displayed on the product detail page. |
| `Preview360` | `string` |  | yes | Reference or markup for a 360-degree product preview shown on the product detail page. |
| `ProductId` | `integer` | yes |  | The unique identifier of the product to update. This is required to identify which product to modify. Use the ProductList or SearchProducts endpoints to find product IDs. |
| `Price` | `number(decimal)` |  | yes | Updated base price of the product in the store's default currency. Only provide this if you want to change the price. Omitting this field or setting to null will preserve the current price. Price changes take effect immediately for new orders. |
| `IsShippingEnabled` | `boolean` |  | yes | Updated shipping requirement flag. Set to true to enable shipping calculations for this product, false to disable. Useful when converting between physical and digital product types. |
| `Description` | `string` |  | yes | Short description of the product, typically displayed in product listings and search results. Keep concise (1-2 sentences) to encourage click-through to the full product page. Supports HTML formatting. |
| `FullDescription` | `string` |  | yes | Detailed product description displayed on the product detail page. Use this for comprehensive product information, specifications, features, and benefits. Supports full HTML formatting including images, tables, and embedded media. |
| `Tags` | `string`[] |  | yes | Array of tag names to associate with the product. Tags enable customers to find products through tag-based navigation and improve search discoverability. Tags that don't exist will be created automatically. Example: ['eco-friendly', 'premium', 'bestseller']. |
| `CategoryIds` | `integer`[] |  | yes | Array of category IDs to assign the product to. A product can belong to multiple categories for cross-listing. At least one category is recommended for the product to appear in storefront navigation. Use the CategoryList endpoint to find available category IDs. |
| `ProductGroupId` | `integer` |  | yes | Links the product to a product group for grouped product management. Product groups allow coordinated pricing, inventory, and promotional rules across related products. Leave null if the product is not part of a group. |
| `SKU` | `string` |  | yes | Stock Keeping Unit - a unique identifier for inventory tracking and external system integration. Must be unique across all products if provided. Used by the SearchProductsBySKU and UpdateStockBySku endpoints. Typically follows your organization's SKU naming convention (e.g., 'BC-GLOSS-500'). |

### InfigoUpdateRewardPoints

Request model for updating a customer's reward points balance. Supports both absolute (set to specific value) and relative (add/subtract) adjustments.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `RewardPoints` | `integer` | yes |  | The reward points value. Interpretation depends on IsAbsoluteAdjustment: If absolute, this is the new total balance. If relative, this is added to (positive) or subtracted from (negative) the current balance. |
| `IsAbsoluteAdjustment` | `boolean` |  |  | If is set to `true`, it will be set to this value. If set to `false`, it will subtract or append. |
| `Message` | `string` |  | yes | A message describing the reason for the adjustment. This message is stored in the reward points history for auditing purposes. |

### InfigoUpdateStockAttribute

Key-value pair model used for product variant attributes and checkout attributes when recording orders through the API.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Key` | `string` | yes | yes | Attribute name |
| `Value` | `string` | yes | yes | Attribute value |

### InfigoUpdateStockBySkuRequest

Request model for updating product stock levels by SKU. Supports both absolute and relative adjustments, and can target products or attribute combinations.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `SKU` | `string` | yes | yes | The SKU (Stock Keeping Unit) of the product or variant to update. This identifies which inventory record to modify. |
| `IncludeAttributeCombination` | `boolean` |  | yes | A flag that indicates whether to order based on attribute combinations or not. |
| `RequireExactMatch` | `boolean` |  | yes | If enabled, this will execute an exact search; otherwise, it will perform a partial match. |
| `StockValue` | `integer` | yes |  | The stock value to apply. Interpretation depends on IsAbsoluteAdjustment: if absolute, this is the new total stock; if relative, this is added to (positive) or subtracted from (negative) the current stock. |
| `IsAbsoluteAdjustment` | `boolean` |  |  | If is set to `true`, it will be set to this value. If set to `false`, it will subtract or append. |

### InfigoUpdateStockBySkuResponseModel

Response model for stock update by SKU operations. Contains the result status, any errors encountered, and details of all items that were updated.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Success` | `boolean` |  |  | Indicates whether the stock update operation completed successfully. Returns true if no errors occurred, false otherwise. Check ContextInfo.ErrorList for details. |
| `ContextInfo` | [`InfigoContextInfo`](infigo-api-schemas.md#infigocontextinfo) |  | yes | Context information containing any errors, warnings, or informational messages generated during the stock update operation. |
| `UpdatedItems` | [`InfigoUpdateStockQuantityResultSkuItemModel`](infigo-api-schemas.md#infigoupdatestockquantityresultskuitemmodel)[] |  | yes | List of items that were updated by this operation. Each entry contains the old and new stock values for a product or attribute combination. |

### InfigoUpdateStockQuantityModel

Request model for updating product stock quantity. Supports both absolute and relative stock adjustments.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `ProductId` | `integer` | yes |  | The unique identifier of the product whose stock level should be updated. The product must exist and have inventory management enabled. Use ProductList or SearchProducts to find valid product IDs. |
| `StockValue` | `integer` | yes |  | The stock quantity value to apply. Interpretation depends on IsAbsoluteAdjustment: When absolute (true): Sets stock to this exact value. When relative (false): Positive values add to stock, negative values subtract from stock. Example: StockValue=100 with IsAbsoluteAdjustment=true sets stock to 100 units. |
| `IsAbsoluteAdjustment` | `boolean` |  | yes | If is set to `true`, it will be set to this value. If set to `false`, it will subtract or append. |
| `Attributes` | [`InfigoUpdateStockAttribute`](infigo-api-schemas.md#infigoupdatestockattribute)[] |  | yes | For products with attribute-based inventory management (ManageStockByAttributes), specify the attribute combination to update. Each entry maps an attribute name to its selected value. Required when the product uses variant-level stock tracking. Omit for products with simple stock management. |

### InfigoUpdateStockQuantityResultModel

Response model containing the result of a stock quantity update operation.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Success` | `boolean` |  |  | Indicates whether the stock update operation completed successfully. When false, check ContextInfo.ErrorList for details about what went wrong. |
| `ContextInfo` | [`InfigoContextInfo`](infigo-api-schemas.md#infigocontextinfo) |  | yes | Contains additional context about the operation including any error messages. Check the ErrorList property when Success is false to understand why the update failed (e.g., invalid product ID, inventory method mismatch, validation errors). |

### InfigoUpdateStockQuantityResultSkuItemModel

Result model for a single item updated in a stock update by SKU operation. Provides before and after stock values for auditing and verification.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Id` | `integer` |  |  | The unique identifier of the product or attribute combination that was updated. |
| `Type` | [`InfigoSkuEntityType`](infigo-api-schemas.md#infigoskuentitytype) |  |  | Indicates whether this is a main product or a product attribute combination (variant). Possible values: - `0` - Product - SKU belongs to the main product. - `1` - ProductAttributeCombination - SKU belongs to a product attribute combination (variant). |
| `SKU` | `string` |  | yes | The SKU (Stock Keeping Unit) of the item that was updated. |
| `OldStockValue` | `integer` |  |  | The stock quantity before the update was applied. |
| `NewStockValue` | `integer` |  |  | The stock quantity after the update was applied. |

### InfigoUpdateStorefrontModel

Request model for updating an existing storefront. All properties are optional - only specify the properties you want to change.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `StatusId` | [`InfigoUpdateStorefrontModelStatus`](infigo-api-schemas.md#infigoupdatestorefrontmodelstatus) |  |  | The new status for the storefront. Only certain status transitions are allowed. The storefront must be in Active status to be updated to Inactive or Test. Possible values: - `1` - Active - Set the storefront to fully operational, accepting customer traffic. - `2` - Inactive - Set the storefront to inactive, preventing customer access but preserving configuration. - `3` - Test - Set the storefront to test mode for QA/staging purposes. |
| `Name` | `string` | yes | yes | The unique name for the storefront. This name is used for identification in the admin interface and may appear in URLs. Must be unique across all storefronts. |
| `Description` | `string` |  | yes | A detailed description of the storefront's purpose, target audience, or business context. This is for administrative reference and is not typically displayed to customers. |
| `Aliases` | `string`[] |  | yes | A list of URL aliases (domain names or subdomains) that will route to this storefront. Aliases allow the storefront to be accessed via multiple URLs. Example: ['shop.example.com', 'store.example.com'] |

### InfigoUpdateStorefrontModelStatus

Valid status values that can be set when updating a storefront. Only certain status transitions are permitted. Possible values: - `1` - Active - Set the storefront to fully operational, accepting customer traffic. - `2` - Inactive - Set the storefront to inactive, preventing customer access but preserving configuration. - `3` - Test - Set the storefront to test mode for QA/staging purposes.

Type: `integer` enum: `1`, `2`, `3`

### InfigoUploadLocation

Represents an upload location configuration where files can be uploaded via the API. Upload locations provide controlled entry points for file submissions with associated metadata and MIS integration.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `Id` | `integer` |  |  | The unique identifier of the upload location. |
| `Name` | `string` |  | yes | The display name of the upload location for identification in admin interfaces and API responses. |
| `Description` | `string` |  | yes | A detailed description of the upload location's purpose, accepted file types, or processing rules. |
| `Enabled` | `boolean` |  |  | Indicates whether the upload location is currently accepting file uploads. When false, upload attempts to this location will be rejected. |
| `MisConfigurations` | [`InfigoApiMisConfig`](infigo-api-schemas.md#infigoapimisconfig)[] |  | yes | MIS configuration mappings for integrating uploaded files with external MIS systems. |

### InfigoUploadMexResponseV2

The response payload.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `ActionId` | `string(uuid)` |  | yes | The ID of the queued artifact import action. Use this to poll job status. |

### InfigoUsages

Represents a record of where a quote has been used, linking to orders and jobs.

| Property | Type | Req | Nullable | Description |
|---|---|---|---|---|
| `OrderId` | `string` |  | yes | The unique identifier of the order where this quote was used. |
| `JobId` | `string` |  | yes | The unique identifier of the job associated with this quote usage. |

