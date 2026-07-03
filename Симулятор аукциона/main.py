from abc import ABC, abstractmethod
import random

class Subject(ABC):
    def __init__(self):
        self.observers = []
    def attach(self, member):
        self.observers.append(member)
    def detach(self, member):
        self.observers.remove(member)
    def notify(self, message):
        for member in self.observers:
            member.update(message)

class Strategy(ABC):
    @abstractmethod
    def decide_bid(self, current_price, lot_name, balance):
        ...
class AgressiveStrategy(Strategy):
    def decide_bid(self, current_price, lot_name, balance):
        bid = current_price * 1.5
        return bid if bid <= balance else balance #всегда на 50%, если нет возможности, ставит всё

class ConservativeStrategy(Strategy):
    def decide_bid(self, current_price, lot_name, balance):
        increase = random.uniform(0.1, 0.2)
        bid = current_price * (1 + increase)
        return bid if bid <= balance else None

class SniperStrategy(Strategy):
    def decide_bid(self, current_price, lot_name, balance):
        if random.random() <= 0.3:
            return current_price + random.randint(10, 50)
        return None

class Member:
    def __init__(self, num_id, name, balance = 1000, strategy = None):
        self.num_id = num_id
        self.name = name
        self.balance = balance
        self.current_bid = 0
        self.strategy = strategy or ConservativeStrategy()
        self.won_lots = []
    def update(self, message):
        lot_name, new_price, winner_id = message
        print(f"{self.name}, Лот '{lot_name}' обновлен: {new_price}$ (лидер: {winner_id})")
        if winner_id == self.num_id:
            print(f"{self.name}, вы - текущий лидер!")
    def make_bid(self, auction, lot_name, amount):
        if amount>  self.balance:
            print(f"{self.num_id} недостаточно средств!")
            return False
        return auction.place_bid(lot_name, amount, self.num_id)

class Auction(Subject):
    def __init__(self):
        super().__init__()
        self.lots = {}
        self.highest_bidder = {}
    def add_lot(self, name, start_price):
        self.lots[name] = start_price
        self.highest_bidder[name] = None
        print(f"Добавлен лот {name} (стартовая цена: {start_price})")
    def place_bid(self, lot_name, amount, member_id):
        if lot_name not in self.lots:
            print(f"Лот {lot_name} не найден")
            return False
        if amount <= self.lots[lot_name]:
            print(f"Ставка {amount} не превышает текущую {self.lots[lot_name]}")
            return False

        self.lots[lot_name] = amount
        self.highest_bidder[lot_name] = member_id
        message = (lot_name, amount, member_id)
        self.notify(message)
        return True

auction = Auction()
member1 = Member(410,"Степан", 12000)
member2 = Member(144, "Аннушка")
member3 = Member(256, "Порфирий", 6000)

auction.add_lot("Голубая волга", 1000)
auction.add_lot("Обезьянья лапка", 500)
auction.attach(member1)
auction.attach(member2)
auction.attach(member3)

member1.make_bid(auction, "Голубая волга", 1000)
member3.make_bid(auction, "Голубая волга", 3000)
member1.make_bid(auction, "Голубая волга", 4000)
