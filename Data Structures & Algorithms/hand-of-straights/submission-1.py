class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False
        
        count = Counter(hand)
        for card in sorted(count):
            needed = count[card]
            if needed > 0:

                for next_card in range(card, card + groupSize):
                    if count[next_card] < needed:
                        return False
                    count[next_card] -= needed
        
        return True
        