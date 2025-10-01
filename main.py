# import required libraries
import sounddevice as sd
from scipy.io.wavfile import write
import wavio as wv
# sampling frequency
freq= 44100

# Recording duration
duration = 5

print("registration has started")
# Start recorder with  the given values of
# duration and sample frequency
recording = sd.rec(int(duration*freq),samplerate=freq,channels=1, dtype='int16')

# Record audio for the given number of seconds
sd.wait()
print("registration is over")
# This will convert the NumPy array to an audio
# file with the given sampling frequency
#tek boyutluysa iki boyutlu hale getir
if recording.ndim == 2 and recording.shape[1] ==1:
    recording = recording[:,0]

# Convert the NumPy array to audio file
write("recording1.wav", freq, recording)
print("recording saved as recording1.wav")
