class FieldMatcher:

    def __init__(self, profile):
        self.profile = profile

    def get_value(self, field):

        text = " ".join([
            str(field.get("placeholder", "")),
            str(field.get("name", "")),
            str(field.get("id", "")),
            str(field.get("ariaLabel", "")),
            str(field.get("type", ""))
        ]).lower()

        mapping = {
            "first": self.profile.get("first_name"),
            "last": self.profile.get("last_name"),
            "email": self.profile.get("email"),
            "phone": self.profile.get("phone"),
            "city": self.profile.get("city"),
            "country": self.profile.get("country")
        }

        for key, value in mapping.items():
            if key in text:
                return value

        return None