"""Shared configuration for all Famulor blocks."""

from backend.sdk import ProviderBuilder

# Famulor bills calls to the workspace that owns the API key, so there is no
# per-run platform cost to pass through here.
famulor = (
    ProviderBuilder("famulor")
    .with_description("AI voice agents for inbound and outbound phone calls")
    .with_api_key("FAMULOR_API_KEY", "Famulor API Key")
    .build()
)

TEST_CREDENTIALS = famulor.get_test_credentials()

TEST_CREDENTIALS_INPUT = {
    "provider": TEST_CREDENTIALS.provider,
    "id": TEST_CREDENTIALS.id,
    "type": TEST_CREDENTIALS.type,
    "title": TEST_CREDENTIALS.title,
}
