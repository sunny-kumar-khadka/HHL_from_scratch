import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch

def plot_amplitude_comparison(classical,
                              numpy_sol,
                              qiskit_sol,
                             ):
    plt.style.use('seaborn-v0_8-whitegrid')
    
    colors = {
        'classical': '#2E86AB',      # Modern blue
        'numpy': '#F24236',          # Modern red-orange
        'qiskit': '#43AA8B',         # Modern teal
        'background': '#F8F9FA',     # Light gray background
        'text': '#2C3E50',           # Dark gray text
        'grid': '#E9ECEF'            # Light grid color
    }
    
    labels = ["x1", "x2"] 
    x = np.arange(len(labels))
    width = 0.25
    
   
    fig, ax = plt.subplots(figsize=(10, 6))
    fig.patch.set_facecolor(colors['background'])
    ax.set_facecolor(colors['background'])
    
    
    bars1 = ax.bar(x - width, np.abs(classical.flatten()), width, 
                   label="Classical", color=colors['classical'], 
                   alpha=0.9, edgecolor='white', linewidth=2,
                   capsize=5)
    
    bars2 = ax.bar(x, np.abs(numpy_sol.flatten()), width, 
                   label="NumPy HHL", color=colors['numpy'], 
                   alpha=0.9, edgecolor='white', linewidth=2,
                   capsize=5)
    
    if qiskit_sol is not None:
        bars3 = ax.bar(x + width, np.abs(qiskit_sol.flatten()), width, 
                       label="Qiskit HHL", color=colors['qiskit'], 
                       alpha=0.9, edgecolor='white', linewidth=2,
                       capsize=5)
    
    ax.set_ylabel("Amplitude (|value|)", fontsize=14, fontweight='bold', color=colors['text'])
    ax.set_title("Classical vs NumPy vs Qiskit HHL", fontsize=16, fontweight='bold', 
                 color=colors['text'], pad=20)
    
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=12, fontweight='bold', color=colors['text'])
    

    ax.tick_params(axis='y', labelsize=11, colors=colors['text'])
    ax.set_ylim(0, None)  
    
    
    ax.grid(True, alpha=0.3, color=colors['grid'], linestyle='-', linewidth=0.5)
    ax.set_axisbelow(True)
    
    legend = ax.legend(loc='upper left', frameon=True, fancybox=True, 
                      shadow=True, fontsize=12, framealpha=0.9)
    legend.get_frame().set_facecolor('white')
    legend.get_frame().set_edgecolor(colors['grid'])
    legend.get_frame().set_linewidth(1)
    
    def add_value_labels(bars, values):
        for bar, value in zip(bars, values):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height + 0.01,
                   f'{value:.3f}', ha='center', va='bottom', 
                   fontsize=10, fontweight='bold', color=colors['text'])
    
    add_value_labels(bars1, np.abs(classical.flatten()))
    add_value_labels(bars2, np.abs(numpy_sol.flatten()))
    if qiskit_sol is not None:
        add_value_labels(bars3, np.abs(qiskit_sol.flatten()))
    
    plt.tight_layout()
    plt.subplots_adjust(top=0.9, bottom=0.1, left=0.1, right=0.95)
    
    for spine in ax.spines.values():
        spine.set_edgecolor(colors['grid'])
        spine.set_linewidth(1)
    
    plt.savefig("figures/amplitude_comparison.png", dpi=300, bbox_inches='tight')
    plt.show()
