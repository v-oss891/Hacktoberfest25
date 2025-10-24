def calculate_association_strength(transactions, antecedent, consequent):
    antecedent=set(antecedent)
    consequent=set(consequent)
    count1=sum(1 for m in transactions if antecedent.issubset(m))
    count2=sum(1 for t in transactions if antecedent.issubset(t) and consequent.issubset(t))
    count3=count2/count1 
    count4=sum(1 for m in transactions if consequent.issubset(m))
    count5=count4/len(transactions)
    return count3*(1-count5)
