import random

print("脚本开始执行...")
def number_game():
    select_number =random.randint(1,100)
    times = 0

    print("欢迎进行猜数字游戏")
    print("请输入一个0到100的数字")

    while True:
        guess = input("请输入你猜测的数字（0-100):")

        if not guess.isdigit():
            print("请输入一个有效数字")
            continue

        guess= int(guess)
        times += 1

        if guess < select_number:
            print("你输入的数字小于目标数")
        elif guess > select_number:
            print("你输入的数字大于目标数")
        else :
            print(f"恭喜你用了{times}猜对了{select_number}")
            break
if __name__ == "__main__":
    number_game()
    input("按回车键退出...")