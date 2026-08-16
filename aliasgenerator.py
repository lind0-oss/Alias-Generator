# phone number, e-mail, @, name, location, birthdate, weight, height, gender, race, religion, political affiliation, images
# CLI with command args, it can display the information on the terminal and also create a web page
# never create same person by hash of factors



class Person:
    def __init__(self):
        self.phone_number = None
        self.email = None
        self.username = None
        self.name = None
        self.location = None
        self.birthdate = None
        self.weight = None
        self.height = None
        self.gender = None
        self.race = None
        self.religion = None
        self.political_affiliation = None
        self.images = None
        self.id = None

    def create_nationality_and_phone_number(self):
        pass

    def weight_and_height_and_gender_name_and_image(self):
        pass

    def race(self, nationality: str):
        pass

    def create_hash(self):
        pass

    def verify_hash(self, hash: str):
        pass

    def regen(self):
        print("Regenerating person...")
        a = self.create_nationality_and_phone_number()
        return {
            "person": a ** self.weight_and_height_and_gender_name_and_image() ** self.race(a["nationality"]),
            "hash": self.create_hash()
        }

