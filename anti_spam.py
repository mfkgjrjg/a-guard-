import time
from collections import defaultdict, deque

user_messages = defaultdict(lambda: deque(maxlen=10))

MAX_MESSAGES = 6
TIME_WINDOW = 10

def is_flood(chat_id, user_id):
    now = time.monotonic()
    key = (chat_id, user_id)
    messages = user_messages[key]

    messages.append(now)

    while messages and now - messages[0] > TIME_WINDOW:
        messages.popleft()

    return len(messages) >= MAX_MESSAGES
