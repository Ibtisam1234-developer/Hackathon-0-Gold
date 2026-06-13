# Twitter/X Integration Skill

This skill enables the AI Employee to manage Twitter/X content, including posting tweets and retrieving account metrics using the Twitter/X API v2.

## Integration
- **Platform**: Twitter/X API v2 (OAuth 2.0)
- **Authentication**: Bearer Token, API Key, API Secret, Access Token, Access Secret.
- **DRY_RUN Mode**: Enabled by default for all write operations.

## Available Tools
- `post_tweet(text, reply_to_id)`
- `get_twitter_summary()`

## Critical Rules
1. **HITL Approval**: All tweets MUST be approved via a file in `/Vault/Pending_Approval/` before any posting action.
2. **DRY_RUN**: Always check `DRY_RUN=true` before making any API calls to Twitter.
3. **Logging**: Log all API actions to `/Vault/Logs/twitter_YYYY-MM-DD.json`.
4. **Rate Limit**: Max 50 tweets/day.
5. **Draft Workflow**: Drafts start in `/Vault/Social/Twitter/Drafts/` and move to `/Vault/Social/Twitter/Published/` upon success.
