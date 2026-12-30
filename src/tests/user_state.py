user_dict = {}


events = [
    {"user": "marcel", "city": "Edinburgh", "time": "12:00"},
    {"user": "marcel", "city": "Warsaw", "time": "12:30"},
]

for login in events:
    username = login["user"]
    user_state = user_dict.get(username)

    if user_state is None:
        print("First login recorded")
        user_dict[username] = {"city": login["city"], "time": login["time"]}
    else:
        print(
            f"Previous login: {user_state['city']} at {user_state['time']}; "
            f"new login: {login['city']} at {login['time']}"
        )
        user_dict[username] = {"city": login["city"], "time": login["time"]}
