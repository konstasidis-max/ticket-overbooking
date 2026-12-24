"""Custom exceptions for the ticket-overbooking application."""


class AppException(Exception):
    """Base class for all application-related exceptions."""


class NotFoundException(AppException):
    """Raised when a requested resource (e.g. event, ticket, user, role) is not found."""


class DatabaseException(AppException):
    """Raised when a database operation fails."""


class UnauthorizedException(AppException):
    """Raised when authentication fails or token is missing/invalid."""


class ForbiddenException(AppException):
    """Raised when the user lacks permissions for an action."""


class BookingException(AppException):
    """Base class for booking-related errors."""


class OverbookingLimitException(BookingException):
    """Raised when a booking exceeds the allowed overbooking capacity."""


class DuplicateBookingException(BookingException):
    """Raised when a user tries to create a duplicate booking."""