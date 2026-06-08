from normal_member import NormalMember
from vip_member import VIPMember
from storage import Storage

class Gym:
    def __init__(self):
        self.storage = Storage()
        self.members = self.storage.load()

    def add_member(self, member_type, member_id, name):
        if member_type == "Normal":
            member = NormalMember(member_id, name)
        else:
            member = VIPMember(member_id, name)
        self.members.append(member.to_dict())
        self.storage.save(self.members)

    def get_members(self):
        return self.members

    def total_profit(self):
        return sum(m["fee"] for m in self.members)
