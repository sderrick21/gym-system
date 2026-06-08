from member import Member

class VIPMember(Member):
    def get_fee(self):
        return 20

    def get_type(self):
        return "VIP"
