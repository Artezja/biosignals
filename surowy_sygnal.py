
import matplotlib.pyplot as plt
from scipy.datasets import electrocardiogram
from scipy.signal import butter, filtfilt

fs = 360 #360 próbek na sekundę 
ekg_surowy = electrocardiogram()[1:2000] #próbki od 1 do 2000

plt.figure(figsize=(10, 4))
plt.plot(ekg_surowy, label="Surowy sygnał", alpha=0.6)
plt.legend()
plt.xlabel("Numer próbki")
plt.ylabel("Napięcie [mV]")
plt.show()
