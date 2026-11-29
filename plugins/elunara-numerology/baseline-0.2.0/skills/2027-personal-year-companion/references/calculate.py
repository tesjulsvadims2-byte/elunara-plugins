"""Optional deterministic arithmetic helper; never sends data over a network."""
def chain(n):
    values=[n]
    while n>9:
        n=sum(map(int,str(n)))
        values.append(n)
    return values

def calculate(month,day,year=2027):
    if any(type(x) is not int for x in (month,day,year)):
        raise ValueError("Use whole-number month, day and calendar year.")
    if not 1<=month<=12 or not 1<=year<=9999:
        raise ValueError("Invalid calendar month or year.")
    limits=[31,29,31,30,31,30,31,31,30,31,30,31]
    if not 1<=day<=limits[month-1]:
        raise ValueError("Invalid birth month/day.")
    universal=chain(year)
    personal=chain(month+day+universal[-1])
    master=next((v for v in personal if v in (11,22,33)),None)
    return {"universal_chain":universal,"personal_chain":personal,
            "personal_year":personal[-1],
            "label":f"{master}/{personal[-1]}" if master else str(personal[-1]),
            "months":[{"month":m,"chain":chain(personal[-1]+m),"number":chain(personal[-1]+m)[-1]} for m in range(1,13)]}
