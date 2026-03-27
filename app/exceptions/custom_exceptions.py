class HiringAppException(Exception):
    status_code = 400
    message = "An error occurred."

    def __init__(self, message: str | None = None):
        super().__init__(message or self.message)
        if message:
            self.message = message


class UserNotFoundException(HiringAppException):
    status_code = 404
    message = "User not found."


class JobNotFoundException(HiringAppException):
    status_code = 404
    message = "Job not found."


class ApplicationNotFoundException(HiringAppException):
    status_code = 404
    message = "Application not found."


class DuplicateEmailException(HiringAppException):
    status_code = 409
    message = "Email already exists."


class DuplicateApplicationException(HiringAppException):
    status_code = 409
    message = "Application already exists for this user and job."


class InvalidStatusTransitionException(HiringAppException):
    status_code = 400
    message = "Invalid application status transition."


class InvalidRoleException(HiringAppException):
    status_code = 400
    message = "Invalid user role."
