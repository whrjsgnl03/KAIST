def solution(slice, n):
    # 피자 조각 수(slice)로 n명의 사람이 최소 한 조각씩 먹으려면
    # n을 slice로 나눈 값을 올림 처리해야 함
    if n % slice == 0:
        return n // slice
    else:
        return (n // slice) + 1

# 문제 설명:
# 피자를 두 조각에서 열 조각까지 원하는 조각 수로 잘라줍니다.
# 피자 조각 수 slice와 피자를 먹는 사람의 수 n이 매개변수로 주어질 때,
# n명의 사람이 최소 한 조각 이상 피자를 먹으려면 최소 몇 판의 피자를 시켜야 하는지 구하는 문제.
