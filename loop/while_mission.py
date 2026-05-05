prompt = '''
*** 원하는 메뉴 번호를 선택하세요. ***
1. 추가
2. 삭제
3. 출력
4. 끝내기
'''

sungjuk_list = []

def add_sungjuk():
    '''아이템을 입력받아 리스트에 추가하는 함수'''

    sno = int(input('번호 : '))
    sname = input('이름 : ')
    score = int(input('성적 : '))
    sungjuk_list.append([sno, sname, score])
    print('새로운 학생정보가 추가되었습니다.')

def del_sungjuk():
    '''순번을 입력받아 해당 아이템을 리스트에서 제거하는 함수'''

    print(f'현재 저장된 아이템의 갯수는 {len(sungjuk_list)}개 입니다.')

    while True:
      i = int(input('제거할 아이템의 순번 : '))
      if i > len(sungjuk_list):
          print('순번이 잘못 입력되었습니다. 확인하고 다시 입력하세요.')
      else:
          sungjuk_list.pop(i - 1)
          print(f'{i}번 위치의 아이템이 제거되었습니다.\n'
                f'현재 저장된 아이템의 갯수는 {len(sungjuk_list)}개 입니다.')
          break
        

def print_sungjuk():
    '''리스트에 저장된 아이템들을 출력하는 함수'''

    i = 0
    while i < len(sungjuk_list):
        print(f'{i} : {sungjuk_list[i]}')
        i += 1

def sungjuk_process():
    '''메뉴를 출력하고 입력받은 번호에 따라 아이템의 추가, 제거, 출력을 반복하는 함수'''

    while True:
        print(prompt)
        choice = int(input())

        if choice == 1:
            add_sungjuk()
        elif choice == 2:
            del_sungjuk()
        elif choice == 3:
            print_sungjuk()
        elif choice == 4:
            print('성적관리 프로그램이 종료되었습니다.')
            break