"""Read Assembly

問題url: https://alpacahack.com/challenges/read-assembly
"""

w_lst = [None] * 5


def func_840():
    w_lst[0] = 0
    func_844()


def func_844():
    w_lst[1] = 0
    func_848()


def func_848():
    w_lst[4] = 1
    func_84c()


def func_84c():
    w_lst[2] = 0
    func_850()


def func_850():
    func_864()


def func_854():
    w_lst[0] = w_lst[0] + w_lst[3]
    func_858()


def func_858():
    w_lst[1] = w_lst[1] + 1
    func_85c()


def func_85c():
    w_lst[4] = w_lst[2]
    func_860()


def func_860():
    w_lst[2] = w_lst[3]
    func_864()


def func_864():
    w_lst[3] = w_lst[2] + w_lst[4]
    func_868()


def func_868():
    if w_lst[1] & 1 == 0:
        func_854()
    else:
        func_86c()


def func_86c():
    w_lst[1] = w_lst[1] + 1
    func_874()


def func_870():
    return w_lst[1] == 0x28


def func_874():
    if not func_870():
        func_85c()


func_840()
print(w_lst)
