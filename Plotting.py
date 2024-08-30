import matplotlib.pyplot as plt
import Statistik

def barplot(strategie: str, stats: Statistik.Statistik):
    fig, ax = plt.subplots()

    labels = ['Personen gesamt', 'beförderte Personen', 'genervte Personen']
    counts = [stats.gesamtpersonen, stats.befoerdertepersonen, stats.genervtepersonen]
    #bar_labels = ['blue', '_red', 'orange']
    bar_colors = ['tab:red', 'tab:blue', 'tab:red', 'tab:orange']

    ax.bar(labels, counts, color=bar_colors)

    ax.set_ylabel('Anzahl')
    ax.set_title('Statistik mit '+strategie+' Strategie')
    #ax.legend(title='Fruit color')

    plt.savefig('Plots/barplot_'+strategie+'.png')
    plt.close()

def histogram(strategie: str, stats: Statistik.Statistik):

    plt.hist(stats.befoerderungsdauer, edgecolor='black')
    plt.title('Beförderungsdauer mit '+strategie+' Strategie')
    plt.xlabel("Beförderungsdauer der angekommenen Personen")
    plt.ylabel("Personen Anzahl")
    plt.savefig('Plots/histogram_'+strategie+'.png')
    plt.close()