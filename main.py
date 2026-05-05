from fileio.fileio_mission import emp_process
from loop.while_mission import sungjuk_process

prompt = '''
*** 파이썬 과제 1 ***
1. while 실습문제
2. fileio 실습문제
9. 과제 실행 테스트 끝내기
'''

def menu():
    while True:
        print(prompt)
        choice = int(input())

        if choice == 1:
            sungjuk_process()
        elif choice == 2:
            emp_process()
        elif choice == 9:
            print('프로그램을 종료합니다.')
            break

if __name__ == '__main__':
    menu()