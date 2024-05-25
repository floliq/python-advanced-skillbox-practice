<<<<<<< HEAD

class Person:
    def __init__(self, name: str, year_of_birth: int, address: str = '') -> None:
=======
import datetime
class Person:
    def __init__(self, name: str, year_of_birth: int, address: str = None) -> None:
>>>>>>> 44b575d789c85ca9c6399cf477e2f014881fbcf4
        self.name: str = name
        self.yob: int = year_of_birth
        self.address: str = address

    def get_age(self) -> int:
        now: datetime.datetime = datetime.datetime.now()
<<<<<<< HEAD
        return self.yob - now.year
=======
        return now.year - self.yob
>>>>>>> 44b575d789c85ca9c6399cf477e2f014881fbcf4

    def get_name(self) -> str:
        return self.name

    def set_name(self, name: str) -> None:
<<<<<<< HEAD
        self.name = self.name

    def set_address(self, address: str) -> None:
        self.address == address
=======
        self.name = name

    def set_address(self, address: str) -> None:
        self.address = address
>>>>>>> 44b575d789c85ca9c6399cf477e2f014881fbcf4

    def get_address(self) -> str:
        return self.address

    def is_homeless(self) -> bool:
        '''
        returns True if address is not set, false in other case
        '''
<<<<<<< HEAD
        return address is None
=======
        return self.address is None
>>>>>>> 44b575d789c85ca9c6399cf477e2f014881fbcf4
