import pandas as pd

# Assuming your dataframe is named 'df'
# df = pd.read_csv('your_file.csv')

class Analyzer:
    def __init__(self, df: pd.DataFrame):
        self.df = df
        
    def compute_sentiment_statistics(self):
        df = self.df
        # 1. Compute percentage breakdown of sentiments per clothing class
        sentiment_by_class = df.groupby(['Class Name', 'sentiment']).size().unstack(fill_value=0)

        # Calculate percentages
        sentiment_percentages = sentiment_by_class.div(sentiment_by_class.sum(axis=1), axis=0) * 100

        print("=" * 80)
        print("PERCENTAGE BREAKDOWN OF SENTIMENTS PER CLOTHING CLASS")
        print("=" * 80)
        print(sentiment_percentages.round(2))
        print("\n")

        # 2. Find clothing classes with highest sentiment percentages
        print("=" * 80)
        print("ANSWERS TO YOUR QUESTIONS")
        print("=" * 80)

        # Check which sentiments are present in the data
        available_sentiments = sentiment_percentages.columns.tolist()

        if 'positive' in available_sentiments:
            max_positive_class = sentiment_percentages['positive'].idxmax()
            max_positive_percentage = sentiment_percentages['positive'].max()
            print(f"✓ Highest POSITIVE sentiment: {max_positive_class} ({max_positive_percentage:.2f}%)")

        if 'negative' in available_sentiments:
            max_negative_class = sentiment_percentages['negative'].idxmax()
            max_negative_percentage = sentiment_percentages['negative'].max()
            print(f"✓ Highest NEGATIVE sentiment: {max_negative_class} ({max_negative_percentage:.2f}%)")

        if 'neutral' in available_sentiments:
            max_neutral_class = sentiment_percentages['neutral'].idxmax()
            max_neutral_percentage = sentiment_percentages['neutral'].max()
            print(f"✓ Highest NEUTRAL sentiment: {max_neutral_class} ({max_neutral_percentage:.2f}%)")

        print("\n")


        # 3. Create summary statistics dataframe
        print("=" * 80)
        print("SUMMARY STATISTICS")
        print("=" * 80)

        summary_stats = {
            'Metric': [],
            'Value': []
        }

        # Total reviews
        summary_stats['Metric'].append('Total Reviews Analyzed')
        summary_stats['Value'].append(len(df))

        # Overall sentiment distribution
        sentiment_dist = df['sentiment'].value_counts()
        for sentiment, count in sentiment_dist.items():
            summary_stats['Metric'].append(f'Total {sentiment.capitalize()} Reviews')
            summary_stats['Value'].append(count)

        # Overall sentiment percentages
        sentiment_pct = (df['sentiment'].value_counts() / len(df) * 100).round(2)
        for sentiment, pct in sentiment_pct.items():
            summary_stats['Metric'].append(f'Percentage {sentiment.capitalize()} Reviews')
            summary_stats['Value'].append(f'{pct}%')

        # Add highest sentiment by class
        for sentiment in available_sentiments:
            max_class = sentiment_percentages[sentiment].idxmax()
            max_pct = sentiment_percentages[sentiment].max()
            summary_stats['Metric'].append(f'Class with Highest {sentiment.capitalize()} Sentiment')
            summary_stats['Value'].append(f'{max_class} ({max_pct:.2f}%)')

        # Total clothing classes
        summary_stats['Metric'].append('Total Clothing Classes Analyzed')
        summary_stats['Value'].append(len(sentiment_by_class))

        # Create summary dataframe
        summary_df = pd.DataFrame(summary_stats)
        print(summary_df.to_string(index=False))
        print("\n")

        # 4. Export summary statistics to CSV
        summary_df.to_csv('sentiment_summary_statistics.csv', index=False)
        print("=" * 80)
        print("✓ Summary statistics exported to 'sentiment_summary_statistics.csv'")
        print("=" * 80)