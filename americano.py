def solution(money: int) -> list[int]:
    """가지고 있는 돈으로 살 수 있는 최대 아메리카노 잔 수와 거스름돈을 반환한다."""
    # 아메리카노 한 잔 가격은 5,500원
    # 최대 잔 수와 남는 돈을 리턴
    
    americano_price = 5500
    
    count, change = divmod(money, americano_price)
    
    answer = [count, change]
    return answer

# 문제 설명:
# 머쓱이는 추운 날에도 아이스 아메리카노만 마십니다.
# 아메리카노는 한 잔에 5,500원입니다.
# 머쓱이가 가지고 있는 돈 money가 매개변수로 주어질 때,
# 머쓱이가 최대로 마실 수 있는 아메리카노의 잔 수와
# 남는 돈을 순서대로 담은 배열을 return 하도록 solution 함수를 완성하세요.
