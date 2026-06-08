from member import Member

class NormalMember(Member):
    def get_fee(self):
        return 30

    def get_type(self):
        return "Normal"
