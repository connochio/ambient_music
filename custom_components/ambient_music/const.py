"""Integration-wide constants for Ambient Music."""

DOMAIN = "ambient_music"

# --- Config entry option keys ---
CONF_MEDIA_PLAYERS = "media_players"
CONF_PLAYLISTS = "playlists"
CONF_PLAYLIST_ID = "playlist_id"
CONF_PLAYLIST_RADIO_MODE = "radio_mode"
CONF_BLOCKERS = "blockers"
VOLUME_SET_CALL_TIMEOUT: float = 5.0
  
# --- Blocker dict keys ---
BLOCKER_ID = "id"
BLOCKER_NAME = "name"
BLOCKER_TYPE = "type"
BLOCKER_INVERT = "invert"
BLOCKER_ENTITY_ID = "entity_id"
BLOCKER_STATE = "state"
BLOCKER_TEMPLATE = "template"

# Device registry identifiers are (domain, identifier) pairs. Releases up to
# v1.4.0-r.0 registered a one-part identifier, migrated in async_setup_entry.
LEGACY_DEVICE_IDENTIFIER = (DOMAIN,)
DEVICE_IDENTIFIER = (DOMAIN, DOMAIN)

DEVICE_INFO = {
    "identifiers": {DEVICE_IDENTIFIER},
    "name": "Ambient Music",
    "manufacturer": "Hillworks",
    "model": "Ambient Music"
}
