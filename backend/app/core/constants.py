"""Constants for RBAC roles and default database values."""

# Roles
ROLE_USER = "USER"
ROLE_ADMIN = "ADMIN"
ROLES = (ROLE_USER, ROLE_ADMIN)

# Default role ID (fallback when not resolved dynamically from roles table)
DEFAULT_ROLE_ID = 1

# Validation / basic limits
MIN_PASSWORD_LENGTH = 8
MAX_USERNAME_LENGTH = 20
MAX_EMAIL_LENGTH = 125
