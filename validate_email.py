import re

EMAIL_PATTERN = re.compile(
    r"^(?=.{1,254}$)"
    r"(?!.*\.\.)"
    r"[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+"
    r"@"
    r"(?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?\.)+"
    r"[A-Za-z]{2,63}$"
)


def validate_email(email):
    email = email.strip()
    if not email or len(email.split("@", 1)[0]) > 64:
        return False

    if email.startswith(".") or email.endswith("."):
        return False

    local_part = email.split("@", 1)[0]
    if local_part.startswith(".") or local_part.endswith("."):
        return False

    return EMAIL_PATTERN.fullmatch(email) is not None


def parse_emails(value):
    return [email for email in re.split(r"[,\s;]+", value.strip()) if email]

if __name__ == "__main__":
    value = input(
        "Enter one or more email addresses (separated by commas, semicolons, or spaces): "
    )

    emails = parse_emails(value)
    if not emails:
        print("No email addresses entered.")
    else:
        for email in emails:
            if validate_email(email):
                print(f"{email} is a valid email address.")
            else:
                print(f"{email} is not a valid email address.")