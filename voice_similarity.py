import librosa
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

def extract_mfcc(filename):
    y, sr = librosa.load(filename, sr=44100)
    mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
    return np.mean(mfcc.T, axis=0)

def calculate_similarity(file1, file2):
    f1 = extract_mfcc(file1)
    f2 = extract_mfcc(file2)
    similarity = cosine_similarity([f1], [f2])[0][0] * 100
    return similarity
