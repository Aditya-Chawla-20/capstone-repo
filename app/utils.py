import matplotlib.pyplot as plt
def plot_history(history, out='history.png'):
    plt.plot(history.get('accuracy', []), label='train_acc')
    plt.plot(history.get('val_accuracy', []), label='val_acc')
    plt.legend()
    plt.savefig(out)
