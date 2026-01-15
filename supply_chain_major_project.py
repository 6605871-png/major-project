# ==========================================
# SUPPLY CHAIN BOTTLENECK & EFFICIENCY ANALYZER
# ==========================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# ------------------------------------------
# 1. Load Dataset
# ------------------------------------------
def load_data(filepath):
    df = pd.read_csv(filepath)
    return df


# ------------------------------------------
# 2. Data Cleaning & Delay Preparation
# ------------------------------------------
def calculate_delays(df):
    delay_columns = [
        'Lead times',
        'Shipping times',
        'Manufacturing lead time'
    ]

    for col in delay_columns:
        df[col] = pd.to_numeric(df[col], errors='coerce')

    return df


# ------------------------------------------
# 3. Average Delay Calculation (NumPy)
# ------------------------------------------
def get_average_delays(df):
    lead_time_avg = np.nanmean(df['Lead times'])
    shipping_time_avg = np.nanmean(df['Shipping times'])
    manufacturing_time_avg = np.nanmean(df['Manufacturing lead time'])

    avg_delays = {
        'Lead Time': lead_time_avg,
        'Shipping Time': shipping_time_avg,
        'Manufacturing Time': manufacturing_time_avg
    }
    return avg_delays


# ------------------------------------------
# 4. Bottleneck Identification (NumPy)
# ------------------------------------------
def identify_bottleneck(avg_delays):
    stages = list(avg_delays.keys())
    delays = np.array(list(avg_delays.values()))

    max_index = np.nanargmax(delays)
    bottleneck_stage = stages[max_index]
    bottleneck_value = delays[max_index]

    return bottleneck_stage, bottleneck_value


# ------------------------------------------
# 5. Cost vs Delay Analysis (NumPy)
# ------------------------------------------
def cost_delay_analysis(df):
    shipping_costs = pd.to_numeric(df['Shipping costs'], errors='coerce')
    total_costs = pd.to_numeric(df['Costs'], errors='coerce')

    avg_cost = {
        'Shipping Cost': np.nanmean(shipping_costs),
        'Overall Cost': np.nanmean(total_costs)
    }

    avg_delay = {
        'Shipping Time': np.nanmean(df['Shipping times']),
        'Lead Time': np.nanmean(df['Lead times'])
    }

    return avg_cost, avg_delay


# ------------------------------------------
# 6. Demand (Sales) Analysis (NumPy)
# ------------------------------------------
def demand_analysis(df):
    df['Number of products sold'] = pd.to_numeric(
        df['Number of products sold'], errors='coerce'
    )

    demand_by_product = (
        df.groupby('Product type')['Number of products sold']
        .sum()
        .sort_values(ascending=False)
    )

    return demand_by_product


# ------------------------------------------
# 7. Visualization Functions
# ------------------------------------------
def plot_delays(avg_delays):
    stages = list(avg_delays.keys())
    delays = list(avg_delays.values())

    plt.bar(stages, delays)
    plt.title("Average Supply Chain Delays (Bottleneck Analysis)")
    plt.xlabel("Supply Chain Stage")
    plt.ylabel("Delay (Days)")
    plt.show()


def plot_cost_vs_delay(avg_cost, avg_delay):
    labels = ['Shipping', 'Overall']
    cost_values = list(avg_cost.values())
    delay_values = list(avg_delay.values())

    x = np.arange(len(labels))
    width = 0.35

    plt.bar(x - width/2, cost_values, width, label='Cost')
    plt.bar(x + width/2, delay_values, width, label='Delay')

    plt.xticks(x, labels)
    plt.ylabel("Value")
    plt.title("Cost vs Delay Comparison")
    plt.legend()
    plt.show()



def plot_demand(demand_by_product):
    plt.figure(figsize=(8, 8))
    plt.pie(
        demand_by_product,
        labels=demand_by_product.index,
        autopct='%1.1f%%',
        startangle=140
    )
    plt.title("Product Demand Distribution (Pie Chart)")
    plt.axis('equal')   
    plt.show()



# ------------------------------------------
# 8. MAIN FUNCTION
# ------------------------------------------
def main():
    df = load_data("data/supply_chain_data.csv")

    df = calculate_delays(df)

    # Delay & bottleneck analysis
    avg_delays = get_average_delays(df)

    print("\nAverage Delays (in days):")
    for stage, delay in avg_delays.items():
        print(f"{stage}: {delay:.2f}")

    bottleneck_stage, bottleneck_value = identify_bottleneck(avg_delays)
    print(f"\n🚨 Bottleneck Stage: {bottleneck_stage}")
    print(f"Average Delay: {bottleneck_value:.2f} days")

    plot_delays(avg_delays)

    # Cost vs Delay analysis
    avg_cost, avg_delay = cost_delay_analysis(df)

    print("\nAverage Costs:")
    for cost, value in avg_cost.items():
        print(f"{cost}: {value:.2f}")

    plot_cost_vs_delay(avg_cost, avg_delay)

    # Demand analysis
    demand_by_product = demand_analysis(df)

    print("\nTop Selling Products:")
    print(demand_by_product.head())

    plot_demand(demand_by_product)


# ------------------------------------------
# 9. PROGRAM START
# ------------------------------------------
if __name__ == "__main__":
    main()
