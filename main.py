"""
MiniVenmo! Imagine that your phone and wallet are trying to have a beautiful
baby. In order to make this happen, you must write a social payment app.
Implement a program that will feature users, credit cards, and payment feeds.


Questions:
1. Complete the `MiniVenmo.create_user()` method to allow our application to create new users.


2. Complete the `User.pay()` method to allow users to pay each other. Consider the following: if user A is paying user B, user's A balance should be used if there's enough balance to cover the whole payment, if not, user's A credit card should be charged instead.


3. Venmo has the Feed functionality, that shows the payments that users have been doing in the app. If Bobby paid Carol $5, and then Carol paid Bobby $15, it should look something like this


Bobby paid Carol $5.00 for Coffee
Carol paid Bobby $15.00 for Lunch


Implement the `User.retrieve_activity()` and `MiniVenmo.render_feed()` methods so the MiniVenmo application can render the feed.


4. Now users should be able to add friends. Implement the `User.add_friend()` method to allow users to add friends.
5. Now modify the methods involved in rendering the feed to also show when user's added each other as friends.

"""



class User:
    def __init__(self, name):
        self.name = name
        self.balance = 0 # wallet
        self.credit = 0 # credit
        self.activity = []
        self.friends = set()

    def pay(self, recipient, amount, reason):
        if self.balance >= amount:
            self.balance -= amount
        else:
            needed = amount - self.balance
            self.credit -=needed
            self.balance = 0
        recipient.balance += amount
        activity_str = f"{self.name} paid {recipient.name} {amount} for reason {reason}"
        self.activity.append(activity_str)
        recipient.activity.append(activity_str)

    def retrieve_activity(self):
        return self.activity
    
    def add_friend(self, friend):
        self.friends.add(friend.name)
        friend.friends.add(self.name)
        activity_str = f"{self.name} added {friend.name} as friend"
        self.activity.append(activity_str)
        friend.activity.append(activity_str)


class MiniVenmo:
    def __init__(self):
        self.users = []
        self.feed = []

    def create_user(self, name):
        user = User(name)
        self.users.append(user)
        return user

    def render_feed(self):
        for user in self.users:
            self.feed.extend(user.activity)
        return self.feed
        
if __name__ == "__main__":

    app = MiniVenmo()

    alice = app.create_user("Alice")
    bob = app.create_user("Bob")
    dmitry = app.create_user("Dmitry")

    alice.balance = 10
    bob.balance = 10
    dmitry.balance = 100

    print("\n")
    alice.pay(bob, 15, 'for birthday')
    print(f"{alice.balance=}")
    print(f"{alice.credit=}")
    print(f"{bob.balance=}")

    alice.add_friend(dmitry)

    print(f"\n{alice.retrieve_activity()=}")

    dmitry.add_friend(bob)
    print(f"\n{dmitry.retrieve_activity()=}")

    print(f"\n{app.render_feed()=}")

    print("\n")

