from data.void_tags import void_tags

def is_void(tag):
    if tag in void_tags:
        return True

    return False