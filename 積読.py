class Stack:
    def __init__(self):
        self._stack = []

    def push(self, x):
        self._stack.append(x)

    def pop(self):
        if self.is_empty():
            return None
        return self._stack.pop()

    def top(self):
        if self.is_empty():
            return None
        return self._stack[-1]

    def is_empty(self):
        return len(self._stack) == 0

    def size(self):
        return len(self._stack)

    def print_from_top(self):
        if not self.is_empty():
            for i in range(self.size() - 1, -1, -1):
                print(self._stack[i])


def remaining_page_case(book_stack, remaining_page):
    if book_stack.is_empty():
        return

    next_book = book_stack.pop()

    if next_book > remaining_page:
        next_book -= remaining_page
        book_stack.push(next_book)
    elif next_book < remaining_page:
        remaining_page_case(book_stack, remaining_page - next_book)
    # ちょうど読み切ったときは何もしない


# 行動回数
N = int(input())

book_stack = Stack()

for _ in range(N):
    values = input().split()
    action = values[0]
    page = int(values[1])

    if action == "buy_book":
        book_stack.push(page)

    elif action == "read":
        if book_stack.is_empty():
            break

        now_book = book_stack.pop()

        # 読むページ数が今読んでいる本のページ数より少ないときは、今読んでいる本のページ数を減らして山に積み直す
        if now_book > page:
            now_book -= page
            book_stack.push(now_book)
        # 読むページ数が今読んでいる本のページ数より多いときは、次の本を読む必要がある
        elif now_book < page:
            remaining_page_case(book_stack, page - now_book)
        # ちょうど読み切ったときは何もしない
        

# 山に残っている本の冊数
print(book_stack.size())

# 未読のページ数
unread_page = 0
while not book_stack.is_empty():
    unread_page += book_stack.pop()
print(unread_page)
