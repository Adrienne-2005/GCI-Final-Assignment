from matplotlib.pyplot import figure, title, xlabel, ylabel, ylim, legend, savefig, tight_layout, show
from seaborn import set_style, barplot
from matplotlib.patches import Patch

def plot_bargraph(df):
    labels = {
        'Missing': 'Legacy / Missing\n(No Web Cap)',
        'WC': 'Web Capable\n(WC)',
        'WCMB': 'Web & Messaging\n(WCMB)',
        'UNKW': 'Unknown Code\n(UNKW)'
    }
    order = list(labels.values())

    data = (
        df.assign(webcap = df['hnd_webcap'].fillna('Missing').map(labels), 
        condition = df['refurb_new'].map({'N': 'New (N)', 'R': 'Refurbished (R)'})).dropna(subset=['condition']).groupby(['webcap', 'condition'], as_index = False).agg(count = ('churn', 'count'), churn_pct = ('churn', lambda x: x.mean() * 100)))

    figure(figsize=(10, 8))
    set_style("whitegrid")
    bar_graph = barplot(data = data, x = 'webcap', y = 'churn_pct', hue = 'condition', order = order, palette = ['#2b5c8f', '#d95f02'])

    average = df['churn'].mean() * 100
    bar_graph.axhline(average, color = '#444444', ls = '-', label = f'Overall Average Churn ({average:.1f}%)')

    for container, status in zip(bar_graph.containers, ['New (N)', 'Refurbished (R)']):
        sub = data[data['condition'] == status].set_index('webcap').reindex(order)

        for bar, (_, r) in zip(container, sub.iterrows()):
            bar_graph.annotate(
                f"{r['churn_pct']:.1f}%\n(n={int(r['count']):,})",
                (bar.get_x() + bar.get_width() / 2, bar.get_height()),
                xytext = (0, 5), textcoords = "offset points", ha = 'center', fontsize = 9, fontweight = 'bold'
            )

    title('Customer Churn Rate by Handset Web Capability & Condition', fontsize = 15, fontweight = "bold")
    xlabel('Handset Web Capability (hnd_webcap)', fontsize = 15)
    ylabel('Churn Rate (%)', fontsize = 15)
    ylim(0, 72)

    legends = [
        Patch(facecolor='#2b5c8f', label='Retained (Churn = 0)'),
        Patch(facecolor='#d95f02', label='Churned (Churn = 1)'),
    ]
    legend(handles = legends, title = "Handset Condition (refurb_new)", loc = "upper right")

    savefig("result/bar_graph.png")
    tight_layout()
    show()