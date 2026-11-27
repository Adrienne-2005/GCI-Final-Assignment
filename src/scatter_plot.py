from matplotlib.pyplot import figure, title, xlabel, ylabel, savefig, tight_layout, show, xlim, ylim, legend
from seaborn import scatterplot, regplot
from matplotlib.patches import Patch

def plot_scatterplot(df):
    df = df.dropna(subset=['mou_Mean', 'totrev', 'churn'])
    subset = df[['mou_Mean', 'totrev', 'churn']].dropna()
    sampled = subset.sample(n = 3000, random_state = 42)

    figure(figsize=(10, 8))
    scatterplot(data = sampled, x = 'mou_Mean', y = 'totrev', hue = 'churn', palette = {0: '#2b5c8f', 1: '#d95f02'}, alpha = 0.6,s = 30)
    regplot(data = sampled[sampled['churn'] == 0], x = 'mou_Mean', y = 'totrev', scatter = False, color = '#2b5c8f', line_kws = {'linewidth': 2, 'label': 'Retained (Trend)'})
    regplot(data = sampled[sampled['churn'] == 1], x = 'mou_Mean', y = 'totrev', scatter = False, color = '#d95f02', line_kws = {'linewidth': 2, 'linestyle': '-', 'label': 'Churned (Trend)'})

    title('Monthly Minutes of Use (mou_Mean) vs. Total Revenue (totrev) by Churn Status', fontsize = 15, fontweight = 'bold')
    xlabel('Average Monthly Minutes of Use (mou_Mean)', fontsize = 11)
    ylabel('Total Revenue (totrev)', fontsize = 11)
    xlim(0, 3000)
    ylim(0, 10000)

    legends = [
        Patch(facecolor='#2b5c8f', label='Retained (0)'),
        Patch(facecolor='#d95f02', label='Churned (1)'),
    ]
    legend(handles = legends, title = "Status", loc = "upper right")

    savefig('result/scatter_plot.png')
    tight_layout()
    show()