class Solution:
    def countDaysTogether(self, arriveAlice: str, leaveAlice: str, arriveBob: str, leaveBob: str) -> int:
        def days_to_days(date_string):
            days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
            parts = date_string.split("-")
            month = int(parts[0])
            day = int(parts[1])

            for i in range(month - 1):
                day += days_in_month[i]

            return day

        startA = days_to_days(arriveAlice)
        endA = days_to_days(leaveAlice)
        startB = days_to_days(arriveBob)
        endB = days_to_days(leaveBob)
        
        if endA < startB or endB < startA:
            return 0
 
        return min(endA, endB) - max(startA, startB) + 1
