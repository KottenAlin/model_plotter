#%%
import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d import Axes3D
import csv
import math
import os
#%%
def plot_3d_log_log_linear(points, title="3D Log-Log-Linear Plot"):
    """
    Plots a 3D graph with X and Y axes on a log scale and Z axis on a linear scale.
    Expects a list of dictionaries with 'x', 'y', 'z', and 'name'.

    """
    fig = plt.figure(figsize=(10, 7))
    ax = fig.add_subplot(111, projection='3d')

    # Create numpy arrays for all points to allow proper mathematical operations for color mapping
    xs = np.array([np.log2(pt['x']) for pt in points])
    ys = np.array([np.log2(pt['y']) for pt in points])
    zs = np.array([pt['z'] for pt in points])
    names = [pt['name'] for pt in points]

    color = zs / (np.log2(xs)+np.log2(ys)) # Example color mapping based on the product of x and y
    alternative_color = zs**2 / (xs * ys) # Alternative color mapping based on the sum of x and y

    scatter = ax.scatter(xs, ys, zs, c=color, cmap='viridis', s=100)

    # Add trend line (fit a plane to the data)
    coeffs = np.polyfit(xs, zs, 1)
    trend_xs = np.linspace(min(xs), max(xs), 10)
    trend_zs = coeffs[0] * trend_xs + coeffs[1]
    ax.plot(trend_xs, np.full_like(trend_xs, np.mean(ys)), trend_zs, 'r--', linewidth=2, label='Trend')

    # Add labels for each point
    for lx, ly, z, name in zip(xs, ys, zs, names):
        ax.text(lx, ly, z, name, size=10, zorder=1, color='k')

    fig.colorbar(scatter, ax=ax, label='Value (color)')

    ax.set_xlabel('response time')
    ax.set_ylabel(' cost')
    ax.set_zlabel('Inteligence (Linear)')
    ax.set_title(title)

    # Set ticks to be the original numbers (2^n)
    xticks = np.arange(int(np.floor(min(xs))), int(np.ceil(max(xs))) + 1)
    ax.set_xticks(xticks)
    ax.set_xticklabels([f'{2**x:g}' for x in xticks])

    yticks = np.arange(int(np.floor(min(ys))), int(np.ceil(max(ys))) + 1)
    ax.set_yticks(yticks)
    ax.set_yticklabels([f'{2**y:g}' for y in yticks])

    plt.show()
    return color, alternative_color
#%%
def load_data_from_csv(filepath):
    """
    Loads data from a CSV file and formats it for plotting.
    Expects columns: " cost",inteligence,response_time,model_name
    Returns a list of dictionaries with 'x', 'y', 'z', and 'name'.
    """
    points = []
    with open(filepath, mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            if not all(row.values()): # Skip rows with missing values
                continue
            points.append({
                'x': float(row['response_time']),
                'y': float(row[' cost']),
                'z': float(row['inteligence']),
                'name': row['model_name']
            })
    return points

#%%
# Example usage:
if __name__ == "__main__":
    from colorama import init, Fore, Style
    init(autoreset=True)

    file_path = 'models.csv'  # Update this path to your CSV file
    data = load_data_from_csv(file_path)
    #print(data)
    os.system('cls' if os.name == 'nt' else 'clear')
    print(Fore.CYAN + 40*"-")
    colors, alternative_colors = plot_3d_log_log_linear(data)
    colors_sorted_indices = np.argsort(colors)[::-1]
    sorted_names = [data[i]['name'] for i in colors_sorted_indices]
    print(Fore.GREEN + "Models sorted by intelligence (color): \n")
    for i, name in enumerate(sorted_names):
        print(f"{i+1}. {Fore.YELLOW}{name}{Style.RESET_ALL}, : {Fore.MAGENTA}{colors[colors_sorted_indices[i]] / np.mean(colors):.2f}")
    print(Fore.CYAN + 40*"-")
    print(Fore.GREEN + "Models sorted by alternative color mapping: \n")
    alternative_colors_sorted_indices = np.argsort(alternative_colors)[::-1]
    sorted_names_alternative = [data[i]['name'] for i in alternative_colors_sorted_indices]
    for i, name in enumerate(sorted_names_alternative):
        print(f"{i+1}. {Fore.YELLOW}{name}{Style.RESET_ALL}, : {Fore.MAGENTA}{alternative_colors[alternative_colors_sorted_indices[i]]/np.mean(alternative_colors):.2f}")
    print(Fore.CYAN + 40*"-")
    print(Fore.GREEN + "models sorted by value alternative*nomral \n")
    for i, name in enumerate(sorted_names_alternative):
        combined_value = alternative_colors[alternative_colors_sorted_indices[i]] * colors[alternative_colors_sorted_indices[i]]
        print(f"{i+1}. {Fore.YELLOW}{name}{Style.RESET_ALL}, : {Fore.MAGENTA}{combined_value / (np.mean(alternative_colors)*np.mean(colors)):.2f}")
    print(Fore.CYAN + 40*"-")
    print(Fore.GREEN + "models sorted by value alternative + nomral (normalized) \n")
    max_combined = max([alternative_colors[alternative_colors_sorted_indices[i]] * colors[alternative_colors_sorted_indices[i]] for i in range(len(sorted_names_alternative))])
    for i, name in enumerate(sorted_names_alternative):
        combined_value = alternative_colors[alternative_colors_sorted_indices[i]] * colors[alternative_colors_sorted_indices[i]]
        normalized_value = combined_value / max_combined if max_combined > 0 else 0
        print(f"{i+1}. {Fore.YELLOW}{name}{Style.RESET_ALL}, : {Fore.MAGENTA}{normalized_value:.2f}")
    print(Fore.CYAN + 40*"-")