def add_message(text, history=[]):          # BUG: one list shared by every call
    history.append(text)
    return history


print(add_message("hi from Ada"))
print(add_message("hi from Alan"))           # a brand-new conversation?
print(add_message.__defaults__)


def add_message_fixed(text, history=None):
    if history is None:
        history = []                         # a new list on every call
    history.append(text)
    return history


print(add_message_fixed("hi from Ada"))
print(add_message_fixed("hi from Alan"))
