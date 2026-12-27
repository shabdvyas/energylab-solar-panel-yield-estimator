import math
def hourly(panel_kw,peak_sun_hours,temp_c,tilt_deg,lat_deg):
    tilt_gain=1-abs(tilt_deg-lat_deg)*0.004
    derate=1-max(0,temp_c-25)*0.004
    total=0; rows=[]
    for hour in range(6,19):
        frac=math.sin(math.pi*(hour-6)/12)**1.4
        kw=panel_kw*frac*tilt_gain*derate*0.86   # inverter + soiling losses
        rows.append((hour,kw)); total+=kw
    scale=peak_sun_hours/max(0.01,sum(math.sin(math.pi*(h-6)/12)**1.4 for h in range(6,19)))
    return [(h,k*scale* (12/12)) for h,k in rows],total*scale
def main():
    for name,kw,psh,temp,tilt in [("Rooftop Jaipur",3,5.6,38,26),("Rooftop Delhi",5,5.0,34,28),("Balcony Pune",1,4.8,30,18)]:
        rows,daily=hourly(kw,psh,temp,tilt,26)
        peak=max(k for _,k in rows)
        print(f"{name}: {kw} kWp -> {daily:.2f} kWh/day, peak {peak:.2f} kW, ~{daily*30:.0f} kWh/month, capacity factor {daily/(kw*24)*100:.1f}%")
    rows,_=hourly(3,5.6,38,26,26)
    print("Hourly kW:", " ".join(f"{h}:{k:.2f}" for h,k in rows))
if __name__=="__main__": main()
