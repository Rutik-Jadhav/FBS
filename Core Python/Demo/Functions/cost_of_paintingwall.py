# WAP to calculate the cost of the painting based on areas of walls of building.


def paintingCost(cost,*area):
    total_cost = 0
    for a in area:
        total_cost += a

        
    price = cost * total_cost
    print('Total Cost =', price)

paintingCost(45,755,687,65,5,42)
