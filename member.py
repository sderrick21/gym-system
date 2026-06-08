from abc import ABC, abstractmethod

class Member(ABC):
    def __init__(self, member_id, name):
        self._member_id = member_id
        self._name = name

    @abstractmethod
    def get_fee(self):
        pass

    @abstractmethod
    def get_type(self):
        pass

    def to_dict(self):
        return {
            "id": self._member_id,
            "name": self._name,
            "type": self.get_type(),
            "fee": self.get_fee()
        }
