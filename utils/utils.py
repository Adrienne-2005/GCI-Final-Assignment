import pandas as pd
from matplotlib.pyplot import figure, title, xlabel, ylabel, show, savefig
from seaborn import barplot

def load_merged_data():
    client = pd.read_csv('data/Client.csv')
    record = pd.read_csv('data/Record.csv')
    assert client['Customer_ID'].is_unique
    assert record['Customer_ID'].is_unique

    df = pd.merge(client, record, on='Customer_ID', how='inner', validate='one_to_one')
    assert len(df) == len(client) == len(record), "Unmatched Customer_ID values detected!"
    
    missing = (
        df.isna()
        .sum()
        .sort_values(ascending = False)
        .to_frame('missing_count')
    )
    missing['missing_percent'] = missing['missing_count'] / len(df) * 100

    missing_plot = missing[missing['missing_count'] > 0].head(20)
    figure(figsize=(10, 8))
    barplot(data = missing_plot.reset_index(), x = 'missing_percent', y = 'index', color = '#2b5c8f'
    )
    xlabel('Missing values (%)', fontsize = 12)
    ylabel('Column', fontsize = 12)
    title('Missing Values by Column', fontsize = 15, fontweight = 'bold')
    savefig('result/missing_values.png')
    show()

    print(f'Client: {client.shape}')
    print(f'Record: {record.shape}')
    print(f'Merged data: {df.shape}')
    
    print('\nMissing Values Summary:')
    print(missing)

    return df