def solution(new_id):
    # 1단계: 소문자로
    answer = new_id.lower()

    # 2단계: 허용 문자 외 제거
    for c in answer:
        if not (c.islower() or c.isdigit() or c in ['-', '_', '.']):
            answer = answer.replace(c, '')

    # 3단계: 연속된 '.'은 첫 번째만 남김
    result = ''
    dot_cnt = 0  # 연속된 '.' 개수
    for c in answer:
        if c == '.':
            dot_cnt += 1
        else:
            dot_cnt = 0
        if dot_cnt >= 2:
            continue
        result += c
    answer = result

    # 4단계: 앞뒤 '.' 제거
    if answer.startswith('.'):
        answer = answer[1:]
    if answer.endswith('.'):
        answer = answer[:-1]

    # 5단계: 빈 문자열이면 'a'
    if answer == '':
        answer = 'a'

    # 6단계: 15자로 자르고 끝 '.' 제거
    if len(answer) >= 16:
        answer = answer[0:15]
        if answer.endswith('.'):
            answer = answer[:-1]
            
    # 7단계: 3자가 될 때까지 마지막 글자 반복
    elif len(answer) <= 2:
        last_c = answer[-1]
        while len(answer) < 3:
            answer += last_c

    return answer
