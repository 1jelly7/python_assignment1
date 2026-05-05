import pickle

prompt = '''
*** 직원 정보 관리 서비스 ***
1. 새 직원정보 추가
2. 직원정보 삭제
3. 전체 출력
4. 파일에 저장
5. 파일로부터 직원정보 읽어오기
9. 서비스 끝내기
'''

emp_list = {}

file_name = 'employees.dat'

def add_emp():
    '''아이템을 입력받아 사전에 추가하는 함수'''

    empid = input('사번 : ')
    empname = input('이름 : ')
    empno = input('주민번호 : ')
    email = input('이메일 : ')
    phone = input('전화번호 : ')
    salary = int(input('급여 : '))
    job = input('직급 : ')
    dept = input('부서 : ')
    emp_list[empid] = [empid, empname, empno, email, phone, salary, job, dept]
    print('새로운 직원정보가 추가되었습니다.')

def del_emp():
    '''사번을 키로 입력받아 해당 아이템을 사전에서 삭제하는 함수'''

    while True:
      empid = input('삭제할 사번 : ')
      if empid in emp_list:
          del emp_list[empid]
          print(f'{empid} 번 사번의 직원 정보가 삭제되었습니다.')
          break
      else:
          print('사번이 잘못 입력되었습니다. 확인하고 다시 입력하세요.')

def print_emp():
    '''사전에 저장된 아이템들을 출력하는 함수'''

    for key, value in emp_list.items():
        print(f'{key} : {value}')

def save_emp():
    '''사전을 파일에 저장하는 함수'''

    f = open(file_name, 'wb')
    pickle.dump(emp_list, f)
    f.close()
    print(f'{file_name} 파일에 성공적으로 저장되었습니다.')

def load_emp():
    '''파일에 저장된 사전을 불러오고 출력하는 함수'''

    f = open(file_name, 'rb')
    global emp_list
    emp_list = pickle.load(f)
    f.close()
    print(f'{file_name} 파일을 성공적으로 불러왔습니다.')
    print_emp()

def emp_process():
    '''메뉴를 출력하고 입력받은 번호에 따라 아이템의 추가, 제거, 출력, 저장, 불러오기를 반복하는 함수'''

    while True:
        print(prompt)
        choice = int(input())

        if choice == 1:
            add_emp()
        elif choice == 2:
            del_emp()
        elif choice == 3:
            print_emp()
        elif choice == 4:
            save_emp()
        elif choice == 5:
            load_emp()
        elif choice == 9:
            print('직원 관리 프로그램을 종료합니다.')
            break