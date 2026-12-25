def linreg(xs,ys):
    n=len(xs); mx,my=sum(xs)/n,sum(ys)/n
    slope=sum((x-mx)*(y-my) for x,y in zip(xs,ys))/sum((x-mx)**2 for x in xs)
    return slope,my-slope*mx
def bruun_retreat(slr_m,active_width_m,closure_depth_m,berm_m):
    return slr_m*active_width_m/(closure_depth_m+berm_m)
if __name__=="__main__":
    years=[2000,2005,2010,2015,2020,2025]
    shoreline=[120,116,113,107,102,96]  # metres from baseline
    rate,intercept=linreg(years,shoreline)
    print(f"Historical trend: {rate:.2f} m/year")
    for slr in (0.2,0.4,0.7):
        print(f"SLR {slr:.1f} m -> Bruun retreat {bruun_retreat(slr,800,10,2):.1f} m")
    for yr in (2035,2050):
        trend=intercept+rate*yr
        extra=bruun_retreat(0.012*(yr-2025),800,10,2)
        print(f"{yr}: trend position {trend:.0f} m, minus extra SLR retreat {extra:.0f} m -> {trend-extra:.0f} m")
