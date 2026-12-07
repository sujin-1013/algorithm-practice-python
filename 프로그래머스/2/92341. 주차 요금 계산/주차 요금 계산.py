import math

def solution(fees, records):
    answer = []

    car_dict = {}  # 차량별 주차 시간 목록 (마지막 칸은 입차 시각일 수 있음)
    inside = set()  # 아직 주차장 안에 있는 차

    for record in records:
        time = record.split()[0]
        car_num = record.split()[1]
        status = record.split()[2]

        # 시각을 분으로
        new_time = int(time.split(':')[0]) * 60 + int(time.split(':')[1])

        # 주차장 안에 있는 차 갱신
        if status == "IN":
            inside.add(car_num)
        else:
            inside.remove(car_num)

        # IN이면 입차 시각 추가, OUT이면 마지막 칸을 주차 시간으로 바꿈
        if car_num not in car_dict:
            car_dict[car_num] = [new_time]
        else:
            if status == 'IN':
                car_dict[car_num].append(new_time)
            else:
                pre_time = car_dict[car_num][-1]
                car_dict[car_num][-1] = new_time - pre_time

    # 출차 기록 없는 차는 23:59 출차로 처리
    if inside:
        for car_num in inside:
            new_time = int(23) * 60 + int(59)
            pre_time = car_dict[car_num][-1]
            car_dict[car_num][-1] = new_time - pre_time


    # 차량 번호순으로 누적 시간에 요금 계산
    for car_num, car_time in sorted(car_dict.items()):
        total_time = sum(car_time)
        price = fees[1]

        # 기본 시간 초과분은 단위 시간으로 올림
        if total_time > fees[0]:
            price += math.ceil((total_time - fees[0])/fees[2]) * fees[3]

        answer.append(int(price))

    return answer
