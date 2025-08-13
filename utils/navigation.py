class NavigationStack:
    def __init__(self):
        self.stacks = {}

    def push(self, user_id, menu_name):
        if user_id not in self.stacks:
            self.stacks[user_id] = []
        self.stacks[user_id].append(menu_name)

    def pop(self, user_id):
        if user_id in self.stacks and self.stacks[user_id]:
            return self.stacks[user_id].pop()
        return None

    def get_previous(self, user_id):
        if user_id in self.stacks and len(self.stacks[user_id]) > 1:
            return self.stacks[user_id][-2] if len(self.stacks[user_id]) >= 2 else None
        return None

    def clear(self, user_id):
        if user_id in self.stacks:
            self.stacks[user_id] = []

navigation_stack = NavigationStack()