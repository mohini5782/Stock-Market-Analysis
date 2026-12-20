# 1. Check the five-year window
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

for folder in ['charts', 'results']:
    Path(folder).mkdir(exist_ok=True)
raw = pd.read_csv('data/Stock.csv')
raw['Date'] = pd.to_datetime(raw.Date, format='%d-%m-%Y')
prices = raw.set_index('Date').sort_index().loc['2015-09-30':'2020-09-30']
assert prices.index.is_unique and prices.notna().all().all() and (prices > 0).all().all()
print(len(raw), 'source rows;', len(prices), 'dates in the analysis window')
groups = {'Aviation':'AAL ALGT ALK DAL HA LUV', 'Finance':'BCS CS DB GS MS WFC',
          'Healthcare':'BHC JNJ MRK PFE RHHBY UNH', 'Technology':'AAPL AMZN FB GOOG IBM MSFT'}
groups = {k:v.split() for k,v in groups.items()}
benchmark = 'S&P500'
assert set(prices) == set(sum(groups.values(), []) + [benchmark])

# 2. Measure performance and volatility
returns = prices.pct_change(fill_method=None).iloc[1:]
indexed = prices.div(prices.iloc[0])*100
def summarize(r):
    annual = r.mean()*252
    risk = r.std()*252**0.5
    return pd.DataFrame({'cumulative_pct':100*((1+r).prod()-1),
                         'annual_mean_pct':annual*100,'volatility_pct':risk*100,
                         'sharpe':(annual-0.0075)/risk})
stats = summarize(returns)
stats['vs_index_pp'] = stats.cumulative_pct - stats.loc[benchmark,'cumulative_pct']
stats.index.name = 'ticker'
stats.round(4).to_csv('results/stocks.csv')
print(stats.nlargest(5,'cumulative_pct').round(2).to_string())
print('Stocks ahead of index:', (stats.vs_index_pp>0).sum())

# 3. Compare six stocks per group with a common starting value
levels = pd.DataFrame({g:indexed[tickers].mean(axis=1) for g,tickers in groups.items()})
levels[benchmark] = indexed[benchmark]
basket = summarize(levels.pct_change(fill_method=None).iloc[1:])
basket.index.name='group'
basket.round(4).to_csv('results/groups.csv')
print(basket.round(2).to_string())
plt.rcParams.update({'axes.spines.top':False,'axes.spines.right':False})
fig, ax = plt.subplots(figsize=(10,5))
levels.plot(ax=ax,color=['#b74c24','#7155a1','#14836b','#1366b8','#273440'],lw=1.7)
ax.set(title='Growth of 100 starting units by stock group',ylabel='Indexed price',xlabel='')
ax.legend(frameon=False,loc='upper left',ncol=2)
ax.grid(axis='y',alpha=.18)
fig.tight_layout()
fig.savefig('charts/performance.png',dpi=150)
plt.show()

# 4. Compare daily return correlations
corr = returns.corr()
corr.round(4).to_csv('results/correlations.csv')
fig, ax = plt.subplots(figsize=(9,8))
im=ax.imshow(corr,cmap='RdBu_r',vmin=-1,vmax=1)
ax.set_xticks(range(len(corr)),corr.columns,rotation=90)
ax.set_yticks(range(len(corr)),corr.index)
ax.set_title('Daily price returns | Pearson correlation',pad=15)
fig.colorbar(im,ax=ax,shrink=.74)
fig.tight_layout()
fig.savefig('charts/correlation.png',dpi=150)
plt.show()
