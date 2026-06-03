import matplotlib.pyplot as plt

def plot_orders(df):

    daily_orders = (
        df
        .groupby('order_dow')
        .size()
    )

    fig, ax = plt.subplots()

    ax.plot(
        daily_orders.index,
        daily_orders.values
    )

    ax.set_title(
        "Orders by Day of Week"
    )

    ax.set_xlabel("Day")

    ax.set_ylabel("Orders")

    return fig