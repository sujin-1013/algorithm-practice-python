def solution(record):
    answer = []
    user_dict = {}  # 아이디별 최종 닉네임

    for r in record:
        user_status = r.split()[0]

        # 메시지는 아이디로 저장, 닉네임은 최신 값으로 갱신
        if user_status == "Enter":
            user_id = r.split()[1]
            user_name = r.split()[2]
            answer.append(user_id + "님이 들어왔습니다.")
            user_dict[user_id] = user_name
        elif user_status == "Leave":
            user_id = r.split()[1]
            answer.append(user_id + "님이 나갔습니다.")
        elif user_status == "Change":
            user_id = r.split()[1]
            user_name = r.split()[2]
            user_dict[user_id] = user_name

    # 아이디를 최종 닉네임으로 교체
    for i in range(len(answer)):
        user_id = answer[i].split("님")[0]
        answer[i] = user_dict[user_id] + "님" + answer[i].split("님")[1]

    return answer
