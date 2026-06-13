# Facebook & Instagram Integration Skill

This skill enables the AI Employee to manage Facebook and Instagram content, including drafting, scheduling, and publishing posts using the Meta Graph API.

## Integration
- **Platform**: Meta Graph API (v19.0)
- **Authentication**: Meta Page Access Token, Facebook Page ID, Instagram Business Account ID.
- **DRY_RUN Mode**: Enabled by default for all write operations.

## Available Tools
- `create_facebook_post(message, image_url)`
- `get_facebook_page_summary()`
- `create_instagram_post(image_url, caption)`
- `get_instagram_summary()`

## Critical Rules
1. **HITL Approval**: All posts MUST be approved via a file in `/Vault/Pending_Approval/` before any publication action.
2. **DRY_RUN**: Always check `DRY_RUN=true` before making any API calls to Meta.
3. **Logging**: Log all API actions to `/Vault/Logs/facebook_YYYY-MM-DD.json` or `/Vault/Logs/instagram_YYYY-MM-DD.json`.
4. **Rate Limits**:
   - Facebook: max 10 posts/day
   - Instagram: max 10 posts/day
5. **Draft Workflow**: Drafts start in `/Vault/Social/<Platform>/Drafts/` and move to `/Vault/Social/<Platform>/Published/` upon success.
