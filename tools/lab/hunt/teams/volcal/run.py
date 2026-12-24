from lib import *
n="fomc dates typed from memory; "
h.score("Known-date buying: month turn, day before holidays, scheduled Fed days (stocks)",dates(),"volcal",n)
h.score("Month-end rebalancing: sell the month's winner of stocks and bonds into month end",rebal(),"volcal")
h.score("Variance premium (VIX over realised) as timer of stocks against bonds",vrp(),"volcal")
h.score("Same calendar month seasonality in countries, sectors, commodities",same(),"volcal")
